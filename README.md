# mnist-app: deploy a digit classifier to Cloud Run

1. In Colab, upload `model.py` and run `train_mnist_colab.py` (about 2 minutes).
   Download `weights.pt` from the Files panel and put it in this folder.
2. Optional, on your laptop: `pip install torch streamlit pillow`, then `streamlit run app.py`.
3. In Cloud Shell, from this folder:

```
gcloud config set project YOUR-PROJECT-ID
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com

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

4. Open the Service URL that gcloud prints.
