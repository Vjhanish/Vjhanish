# Install the Ultimate Neural Lab profile

1. Extract the ZIP. Upload its contents (not the enclosing folder) to your public `Vjhanish/Vjhanish` profile repository. Keep the `assets`, `docs`, `scripts`, and `.github/workflows` directories intact. Use Git or GitHub Desktop if your upload interface hides `.github`. Replace the old README and remove the old `profile-visuals.yml` workflow if present; it is not needed.
2. The local artwork and animated GIFs display immediately. Calendar artwork is explicitly marked DEMO until real contribution data is retrieved; it does not represent your account activity yet.
3. Under Actions, select **Ultimate profile refresh**, then **Run workflow** on the default branch. Enable Actions if prompted. The workflow requests `contents: write`; organization policy or branch protection must allow the bot to commit. No personal token is required for public data if the repository's GITHUB_TOKEN is permitted to access the GraphQL query. If API access is denied, the job fails without publishing fake data. Review the Actions log before retrying. The workflow runs daily and only commits when assets change.
4. To enable the playable Snake game: Settings → Pages → Build and deployment → Deploy from a branch → select your default branch and `/docs` → Save. After deployment, visit https://vjhanish.github.io/Vjhanish/. Alternatively, open `docs/index.html` locally after extracting; no server or dependencies needed. The README cannot execute JavaScript; the external game link is intentional.
5. Your supplied trophy service is the only trophy endpoint in the README. It and the Shields.io social badges rely on external servers; their live availability is not guaranteed. Local art and GIFs do not rely on image APIs.

## Local regeneration

With Python 3.12 installed, run `python -m pip install Pillow==11.3.0` and `python scripts/render.py --demo` for a sample build. For live data supply your own GitHub token securely as `GITHUB_TOKEN` in your shell and omit `--demo`. Never commit tokens. Images are generated from a GraphQL calendar query and reflect the contributions visible to that token; private activity may be absent. No live GitHub execution was performed when packaging this ZIP.

## Resume and LeetCode edition

- The README uses the resume's name, education, skills, three projects, certifications, association roles and interests. Project status follows the resume (developed, designed, or proposed concept). The personal phone number is intentionally omitted from the public profile. The resume itself is not bundled.
- The resume lists a different GitHub URL (`github.com/vjhanish-at-github`). The profile package keeps `Vjhanish`, the account you supplied previously and whose public profile identifies Hanish J. The alternate URL could not be verified. LinkedIn uses the resume's URL.
- LeetCode displays a verified public snapshot from 9 December 2026 (rank and language/topic counts); click the card for current values. No unverified aggregate total is shown. Update `assets/leetcode.svg` and the accompanying README snapshot when needed.
- The technology badges are original locally hosted monogram icons, not official brand logos. All GIFs use connected bodies, directional eyes and 200 ms adjacent-cell movement (roughly 75 seconds per calendar pass). The playable game uses 240 ms Classic, 155 ms Turbo and 205 ms Portal movement. All local image references, SVG XML, GIF decoding, Python syntax, YAML parsing and JavaScript game logic were checked. Live GitHub workflow, Pages and the external trophy service have not been tested.
