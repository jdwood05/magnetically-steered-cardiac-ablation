# Upload the Project to GitHub

Upload the extracted folder contents so that `README.md`, `check.py`, and `emlab/` appear directly on the repository’s main page. Set the visibility required by your section. Keep the repository private if the course materials are restricted, and invite the professor.

## Option A — GitHub website

1. Sign in to [GitHub](https://github.com/) and use **+ → New repository**. Enter a descriptive name such as `magnetically-steered-cardiac-ablation`, select the visibility, and skip initializing the repository with a README because the project already has one.
2. Select **Create repository**, then **uploading an existing file** in the Quick Setup area. If you already created a commit, use **Add file → Upload files**.
3. Open the extracted project folder in File Explorer and drag the contents into the upload area. Include the source folders and report. Exclude `.venv`, `__pycache__`, and `.pytest_cache` if you ran the code locally. Review the displayed paths and enter a commit message such as `Add verified cardiac ablation simulation`.
4. Commit the files and verify the project README renders on the main page. If GitHub rejects a browser batch for size or count, use GitHub Desktop or upload in smaller batches.

## Option B — GitHub Desktop

1. Install [GitHub Desktop](https://desktop.github.com/) and sign in. Choose **File → Add Local Repository** and select the extracted project folder.
2. If Desktop says the directory does not appear to be a Git repository, choose the offered **create a repository** action. Check that the resulting path is the folder containing `check.py`. Keep the supplied README and ignore file.
3. Confirm the source, report, figures, and results are listed and the virtual environment and caches are excluded. Make a first commit if Desktop has not already made one. Click **Publish repository**, set its visibility, and confirm.
4. Use **Repository → View on GitHub** to confirm the website shows the files. Publish later changes with **Push origin**.

## Confirm access and update the report

1. For a private repository, use **Settings → Collaborators → Add people** and invite the professor’s confirmed GitHub account. Check that the invitation was accepted. Ask an invited teammate to verify access from a separate account. For a public repository, open the link in a signed-out private browser tab.
2. Select **Code → Download ZIP**, extract it to a new location, and check that `check.py`, `requirements.txt`, `emlab/`, and `tests/` are present. Run the Windows instructions from that fresh copy. This verifies what the professor actually downloads.
3. Copy the repository’s main page URL into the report’s title page. Add the real video URL, export the updated PDF, then commit and push the updated Word/PDF copies. Open the final PDF and test both links. Include the two URLs and the required files in the course submission.

[Browser upload](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository) · [Desktop publishing](https://docs.github.com/en/desktop/adding-and-cloning-repositories/adding-an-existing-project-to-github-using-github-desktop) · [Collaborator access](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository) · [Source archive download](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)
