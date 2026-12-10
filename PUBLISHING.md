# Publishing

Public releases are deliberately manual and separate from GitHub tags or releases.
Tests and distribution building run without upload credentials; only the publish
job can request a short-lived OIDC credential.

A PyPI project owner must configure the existing project's [Trusted Publishing
settings](https://pypi.org/manage/project/typst-sympy-calculator/settings/publishing/)
for GitHub Actions:

- Repository owner: `OrangeX4`
- Repository: `typst-sympy-calculator`
- Workflow filename: `publish.yml`
- Environment: `pypi`

Configure the GitHub environment `pypi` to allow only protected release branches
and require review where available. No API token or GitHub repository secret
is needed.

After reviewing and merging the version/changelog changes, run the **Publish Python
package** workflow on `main` with the exact version and leave `publish` disabled for
a verification build. Once reviewed, dispatch the same version with `publish` enabled.
The wheel is installed and tested outside the source checkout before publication.

Verify the publicly listed version and a fresh PyPI installation before releasing
the accompanying VS Code extension. Follow the [PyPI Trusted Publishing
documentation](https://docs.pypi.org/trusted-publishers/adding-a-publisher/)
for account-owner setup.
