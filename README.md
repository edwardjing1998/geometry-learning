# Geometry Learning App

A middle-school geometry presentation built with Flask and Matplotlib. Students move through five visual steps and check their own answer.

## Sample question

Lines `L1` and `L2` are parallel. Two transversals form a triangle. If two interior angles are `55°` and `65°`, find the missing interior angle `X`.

The solution is `X = 180° - 55° - 65° = 60°`.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
python app.py
```

Open <http://localhost:8080>.

## Run with Docker

```bash
docker build -t geometry-learning .
docker run --rm -p 8080:8080 geometry-learning
```

## GitHub Actions → OpenShift setup

1. Create an empty GitHub repository.
2. Unzip this project, then push all files to the repository's `main` branch.
3. In GitHub, open **Settings → Secrets and variables → Actions**.
4. Add these repository secrets:

   - `OPENSHIFT_SERVER`: API URL shown by OpenShift's **Copy login command** page.
   - `OPENSHIFT_TOKEN`: token from the same page.
   - `OPENSHIFT_NAMESPACE`: your OpenShift project/namespace name.

5. Push to `main`, or run **Test and deploy to OpenShift** from the Actions tab.
6. The deployment job prints the public Route URL in its log.

The workflow runs tests, builds the container inside OpenShift, applies the Deployment/Service/Route, waits for rollout, and prints the HTTPS address.

> Learning sandbox tokens can expire. Replace `OPENSHIFT_TOKEN` whenever OpenShift provides a new one.
