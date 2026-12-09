# Install the Vjhanish GitHub profile

1. Extract the ZIP. Copy its contents (including the hidden `.github` folder) to the root of your public `Vjhanish/Vjhanish` profile repository. Preserve the folder structure.
2. Commit the files to the default branch. Do not delete existing unrelated files or workflows. If the repository is new, create it as public with the same name as your account.
3. Open the repository's Actions tab, enable workflows if prompted, select **Profile visuals**, then choose **Run workflow** on the default branch. The first run replaces the four setup SVGs with your actual contribution visuals. It refreshes daily afterward.
4. The workflow uses the repository's built-in GitHub token with `contents: write`. No personal token is required for the default setup. If push is rejected, check repository Actions permissions and default branch protection rules. Review any third-party Actions before enabling them; their release tags are mutable.
5. Review the rendered profile. The trophy URL is exactly your supplied URL. External trophy, statistics, typing and activity services can fail or be rate limited independently of your README. Live rendering has not been tested here. Your private contributions depend on GitHub profile visibility settings.

## Files
- README.md — main profile
- assets/neural-banner.svg — original vector banner
- assets/snake-dark.svg and assets/snake-light.svg — setup placeholders, overwritten by workflow
- profile-3d-contrib/profile-night-green.svg and profile-green.svg — setup placeholders, overwritten by workflow
- .github/workflows/profile-visuals.yml — combined generation workflow

## Credits / upstream docs
- https://github.com/yoshi389111/github-profile-3d-contrib
- https://github.com/Platane/snk
- https://github.com/anuraghazra/github-readme-stats
- https://github.com/DenverCoder1/github-readme-streak-stats

No project titles, contribution counts or accomplishments were invented. Add real projects when ready.
