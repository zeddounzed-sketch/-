# -
# ClipMaster

## Stage 1: protected web page and automatic deploy

Stage 1 is a password-protected FastAPI page deployed as one Modal app.

### Create the Modal Secret (phone)

Do not send any key or password in the chat.

1. Open a mobile browser and sign in to the Modal dashboard.
2. Tap **Secrets**.
3. Tap **Create Secret** or **New Secret**.
4. Choose **Custom secret**.
5. Enter `clipmaster` as the name.
6. Add a key named `APP_PASSWORD` and enter the password chosen for the owner.
7. For later stages, add these keys to the same secret when their values are available:
   `GEMINI_API_KEY`, `CLOUDFLARE_ACCOUNT_ID`, and `CLOUDFLARE_API_TOKEN`.
   Do not add them to GitHub Actions.
8. Tap **Create Secret** or **Save**.

### Create GitHub Actions deploy secrets (phone)

1. Open GitHub in the mobile browser and open this repository.
2. Tap **Settings**.
3. Tap **Secrets and variables**.
4. Tap **Actions**.
5. Tap **New repository secret**.
6. Create `MODAL_TOKEN_ID` with the Modal token ID.
7. Tap **New repository secret** again.
8. Create `MODAL_TOKEN_SECRET` with the Modal token secret.

Do not put the Modal tokens or application password in repository files or chat.

### First deploy

Push or merge changes to `main`. GitHub Actions will run **Deploy ClipMaster**, install
Modal, and execute `modal deploy app.py`.

In GitHub Actions from a phone:

1. Open this repository.
2. Tap **Actions**.
3. Tap **Deploy ClipMaster**.
4. Open the latest run.
5. Confirm that the deploy job is green.

To open the deployed page:

1. Open the Modal dashboard in the mobile browser.
2. Tap **Apps**.
3. Open `clipmaster`.
4. Tap the web endpoint.
5. Enter any username and the value of `APP_PASSWORD` in the browser password prompt.
6. Confirm that the page says **Stage 1 is deployed and protected**.

### Local test

```bash
python -m pip install -r requirements.txt pytest
python -m pytest -q
```