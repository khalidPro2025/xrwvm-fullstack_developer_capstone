# Express + MongoDB backend (IBM Capstone adaptation)

This is an independent implementation, not the IBM starter files. The JSON files in `data/` are **empty placeholders**, not the official course dataset.

## Run

```bash
docker build . -t nodeapp
docker compose up --build -d
docker compose ps
curl http://localhost:3030/fetchDealers
curl http://localhost:3030/fetchDealer/3
curl http://localhost:3030/fetchDealers/Kansas
curl http://localhost:3030/fetchReviews/dealer/29
```

Empty results or 404 are expected until the course data are imported.

## Import official course data

Copy the **official** `dealerships.json` and `reviews.json` files into `data/`, ensuring each is a JSON array and has the fields required by `dealership.js` and `review.js`.

From the `database/` directory, run:

```bash
docker compose cp data/dealerships.json mongo:/tmp/dealerships.json
docker compose cp data/reviews.json mongo:/tmp/reviews.json
docker compose exec mongo mongoimport --db dealerships --collection dealerships --file /tmp/dealerships.json --jsonArray --drop
docker compose exec mongo mongoimport --db dealerships --collection reviews --file /tmp/reviews.json --jsonArray --drop
```

**Warning:** `--drop` replaces existing collections; do not use it on a database with user data you need to keep. Check the imported field names and IDs. This standalone service does not yet implement production-grade authentication/authorization for review insertion.

## Endpoints

- GET `/fetchDealers`
- GET `/fetchDealers/Kansas`
- GET `/fetchDealer/3`
- GET `/fetchReviews`
- GET `/fetchReviews/dealer/29`
- POST `/insert_review` (JSON body with `dealership` and `review`)

For production, restrict CORS, protect write endpoints, and configure MongoDB authentication and backups.
