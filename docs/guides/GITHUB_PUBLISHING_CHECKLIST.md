# GitHub Publishing & Release Checklist

Use this checklist when you are ready to publish your local `main` commits to GitHub. *(Remember: automated swarm runs never run `git push` automatically!)*

---

## 1. Recommended Repository Metadata (Settings → About)

- **Repository Description (1-line GitHub SEO):**
  > `23 pure PowerPoint AI Agent Skills (8+ yrs craft): 3D motion, Morph, kinetic text, video-in-text, interactive decks, linked Excel charts, pitch decks, speaker notes & mobile — LTR/RTL/CJK/BiDi.`

- **Recommended Topics / Tags (copy into GitHub Topics):**
  `powerpoint`, `agent-skills`, `skill-md`, `claude-code`, `antigravity`, `openai-codex`, `cursor`, `morph-transition`, `3d-motion-graphics`, `presentation-design`, `python-pptx`, `ooxml`, `vba`, `rtl-arabic`, `kinetic-typography`, `interactive-presentations`, `pitch-deck`, `data-storytelling`, `infographics`, `slide-master`

- **Social Preview Image (`Settings → Social preview → Upload an image`, `1280×640` recommended):**
  - Use a `1280×640` crop/composite from `docs/assets/overview/architecture_5_domains.png` (clean editorial light card showing `1 Orchestrator + 22 Specialists` across 5 Domains) **OR** a favorite HD keyframe from `docs/assets/slides/slide_01.png`–`slide_08.png`!

---

## 2. Pre-Push Local Verification Checklist

- [ ] Confirm you are on `main` with a clean working tree: `git status`
- [ ] Confirm commits ahead of `origin/main`: `git log --oneline -n 5`
- [ ] Verify all 23 skills pass installer dry-run:
  - Windows: `.\scripts\install-skills.ps1 -DryRun`
  - macOS/Linux: `./scripts/install-skills.sh --dry-run`
- [ ] Verify MP4 reel size stays GitHub-friendly (`< 15 MB`) and montage GIF stays light (`< 4 MB`).
- [ ] Spot-check GitHub-rendered Markdown links, GIFs, and PNG charts right after pushing!
- [ ] Confirm **zero** personal secrets (`.env`, API keys, `.pem`, local `C:\` paths) exist in staged commits.

---

## 3. Exact Push Command (Run Manually When Ready)

```bash
cd /path/to/powerpoint-agent-skills
git status
git log --oneline -n 5
git push origin main
```

### Optional: Tag a Release (`v3.0.0`)
```bash
git tag -a v3.0.0 -m "v3.0.0: 23 pure PowerPoint skills, 222-entry Ideas Encyclopedia, token budgets & showcase reel"
git push origin v3.0.0
```
*(In GitHub **Releases → Draft a new release**, attach `templates/PowerPoint_3D_Motion_Showcase.pptx` and `docs/assets/videos/powerpoint_3d_motion_reel.mp4` for instant one-click download!)*
