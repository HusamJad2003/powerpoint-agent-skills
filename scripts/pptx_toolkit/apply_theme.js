// Inject 12-slot THEME colors and XML-escaped theme/fontScheme name into ppt/theme/theme1.xml
// for PptxGenJS structured decks, auto-fix <c:crossesAt val="autoZero"/>, reject invalid
// <a:srgbClr> / <a:prstDash> values, and strip ZIP directory entries.
//
// Module usage:
//   const { applyTheme } = require("./scripts/pptx_toolkit/apply_theme.js");
//   await pres.writeFile({ fileName: "deck.pptx" });
//   await applyTheme("deck.pptx", {
//     name: "Northwind",
//     colors: { dk1, lt1, dk2, lt2, accent1, accent2, accent3, accent4, accent5, accent6, hlink, folHlink },
//   });
//
// CLI usage:
//   node scripts/pptx_toolkit/apply_theme.js deck.pptx theme.json [out.pptx]
//
// Colors must be six hex digits with NO leading "#".

"use strict";

const fs = require("fs");

// Resolve jszip cleanly via standalone jszip OR bundled beside pptxgenjs.
function loadJSZip() {
  try {
    return require("jszip");
  } catch {
    // Fall through to resolve beside pptxgenjs
  }
  try {
    const pptxgenPath = require.resolve("pptxgenjs");
    return require(require.resolve("jszip", { paths: [pptxgenPath] }));
  } catch {
    throw new Error(
      `Cannot resolve "jszip" or "pptxgenjs" from ${__filename}. ` +
        `Install pptxgenjs or jszip, or run with NODE_PATH pointing to your node_modules folder. Nothing was changed.`
    );
  }
}

const SLOTS = [
  "dk1",
  "lt1",
  "dk2",
  "lt2",
  "accent1",
  "accent2",
  "accent3",
  "accent4",
  "accent5",
  "accent6",
  "hlink",
  "folHlink",
];

const shown = (s) =>
  JSON.stringify(String(s).slice(0, 80)).replace(
    /[\p{C}\u2028\u2029]/gu,
    (c) => "\\u{" + c.codePointAt(0).toString(16) + "}"
  );

const DASHES = [
  "solid",
  "dot",
  "dash",
  "lgDash",
  "dashDot",
  "lgDashDot",
  "lgDashDotDot",
  "sysDash",
  "sysDot",
  "sysDashDot",
  "sysDashDotDot",
];

function escapeXmlAttr(value) {
  return String(value)
    .replace(/[\x00-\x08\x0B\x0C\x0E-\x1F]/g, "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function themeXml(xml, theme) {
  if (!theme || !theme.name) {
    throw new Error("theme.name is required. Nothing was changed.");
  }
  const name = escapeXmlAttr(theme.name);
  const colors = theme.colors || theme;
  for (const k of SLOTS) {
    if (!/^[0-9A-Fa-f]{6}$/.test(String(colors[k]))) {
      throw new Error(
        `theme.colors.${k} is ${JSON.stringify(colors[k])}; it must be six hex digits with no "#" ` +
          `(slots: ${SLOTS.join(" ")}). Nothing was changed.`
      );
    }
  }
  const scheme =
    `<a:clrScheme name="${name}">` +
    SLOTS.map((k) => `<a:${k}><a:srgbClr val="${String(colors[k]).toUpperCase()}"/></a:${k}>`).join("") +
    "</a:clrScheme>";

  const out = xml
    .replace(/<a:clrScheme\b[\s\S]*?<\/a:clrScheme>/, () => scheme)
    .replace(/(<a:(?:theme|fontScheme)\b[^>]*?\bname=")[^"]*"/g, (_, head) => `${head}${name}"`);

  if (!out.includes(scheme)) {
    throw new Error(
      "ppt/theme/theme1.xml has no <a:clrScheme> to replace; this script expects the theme part pptxgenjs writes. Nothing was changed."
    );
  }
  return out;
}

async function applyTheme(deckPath, theme, outPath = deckPath) {
  const zip = await loadJSZip().loadAsync(fs.readFileSync(deckPath));
  const part = "ppt/theme/theme1.xml";
  if (!zip.file(part)) {
    throw new Error(
      `${deckPath} has no ${part}; this script expects a pptxgenjs-generated deck. Nothing was changed.`
    );
  }
  zip.file(part, themeXml(await zip.file(part).async("string"), theme));

  for (const name of Object.keys(zip.files)) {
    if (!name.endsWith(".xml")) continue;
    const xml = await zip.file(name).async("string");

    const bad = xml.match(/<a:srgbClr val="((?![0-9A-Fa-f]{6}")[^"]*)"/);
    if (bad) {
      throw new Error(
        `${shown(name)} has an <a:srgbClr> whose val is ${shown(bad[1])}, not six hex digits. ` +
          `Usually a scheme color was passed to a hex-only option (valGridLine.color, catGridLine.color, ` +
          `shadow.color, or chartColors / invertedColors on a one-series bar chart). Nothing was changed.`
      );
    }

    const dash = [...xml.matchAll(/<a:prstDash val="([^"]*)"/g)].find(
      (m) => !DASHES.includes(m[1].trim())
    );
    if (dash) {
      throw new Error(
        `${shown(name)} has an invalid <a:prstDash val=${shown(dash[1])}>. ` +
          `Use one of: ${DASHES.join(" ")}. Nothing was changed.`
      );
    }

    if (xml.includes('<c:crossesAt val="autoZero"/>')) {
      zip.file(
        name,
        xml.replaceAll('<c:crossesAt val="autoZero"/>', '<c:crosses val="autoZero"/>')
      );
    }
  }

  for (const name of Object.keys(zip.files)) {
    if (zip.files[name].dir) delete zip.files[name];
  }

  fs.writeFileSync(
    outPath,
    await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" })
  );
}

module.exports = { applyTheme, SLOTS, DASHES, escapeXmlAttr, themeXml };

if (require.main === module) {
  const [deck, themeFile, out] = process.argv.slice(2);
  if (!deck || !themeFile) {
    console.error("usage: node apply_theme.js deck.pptx theme.json [out.pptx]");
    process.exit(2);
  }
  let theme;
  try {
    theme = JSON.parse(fs.readFileSync(themeFile, "utf8"));
  } catch (e) {
    console.error(`Error: cannot read ${themeFile} as JSON (${e.message}). Nothing was changed.`);
    process.exit(1);
  }
  applyTheme(deck, theme, out || deck).then(
    () => console.log(`Theme written to ${out || deck}`),
    (e) => {
      console.error(`Error: ${e.message}`);
      process.exit(1);
    }
  );
}
