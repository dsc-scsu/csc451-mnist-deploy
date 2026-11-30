# mnist-app: deploy a digit classifier to Cloud Run

1. In Colab, upload `model.py` and run `train_mnist_colab.py` (about 2 minutes).
   Download `weights.pt` from the Files panel and put it in this folder.
2. Optional, on your laptop: `pip install torch streamlit pillow`, then `streamlit run app.py`.
3. In Cloud Shell, from this folder, run the one-time setup:

```
gcloud config set project YOUR-PROJECT-ID
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com
```

4. Give Cloud Build permission to use the project (once per project). New projects need this;
   without it, the deploy fails with `PERMISSION_DENIED`. These commands read your project ID
   from step 3, so there is nothing to replace:

```
PROJECT_ID=$(gcloud config get-value project)
PROJECT_NUMBER=$(gcloud projects describe $PROJECT_ID --format='value(projectNumber)')

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" \
    --role="roles/run.builder"
```

   The permission can take a minute or two to take effect. If the deploy still shows
   `PERMISSION_DENIED`, wait two minutes and run it again.

5. Deploy:

```
gcloud run deploy mnist-app --source . \
    --region us-east4 \
    --allow-unauthenticated \
    --port 8080 \
    --memory 2Gi \
    --timeout 3600 \
    --session-affinity \
    --min-instances 0 \
    --max-instances 2
```

6. Open the Service URL that gcloud prints.
