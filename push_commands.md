
# Logg inn med 
gcloud auth login

# for å opprette image i artifact registry
´´´
docker buildx build --platform linux/amd64 -t europe-north2-docker.pkg.dev/skjellfjord/ptracker/ptracker:latest . --push
´´´

# for å pushe opp nytt image fra artifact registry
 gcloud run deploy ptracker --image europe-north2-docker.pkg.dev/skjellfjord/ptracker/ptracker:latest --region europe-north2 --platform managed --allow-unauthenticated

