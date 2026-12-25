const express = require('express');
const cors = require('cors');
const mongoose = require('mongoose');
const Dealership = require('./dealership');
const Review = require('./review');

const app = express();
app.use(express.json({ limit: '128kb' }));
app.use(cors({ origin: process.env.CORS_ORIGIN || false }));
const PORT = Number(process.env.PORT || 3030);
const mongoUrl = process.env.MONGO_URL || 'mongodb://localhost:27017/dealerships';

const asyncRoute = fn => (req, res, next) => Promise.resolve(fn(req, res, next)).catch(next);
const numericId = value => /^\d+$/.test(String(value)) ? Number(value) : null;

app.get('/health', (req, res) => res.json({ status: mongoose.connection.readyState === 1 ? 'ok' : 'database unavailable' }));
app.get('/fetchDealers', asyncRoute(async (req, res) => {
  res.json(await Dealership.find({}).sort({ id: 1 }).lean());
}));
app.get('/fetchDealers/:state', asyncRoute(async (req, res) => {
  const state = String(req.params.state).trim();
  res.json(await Dealership.find({ state: { $regex: `^${state.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}$`, $options: 'i' } }).sort({ id: 1 }).lean());
}));
app.get('/fetchDealer/:id', asyncRoute(async (req, res) => {
  const id = numericId(req.params.id);
  if (id === null) return res.status(400).json({ error: 'Invalid dealer id' });
  const dealer = await Dealership.findOne({ id }).lean();
  if (!dealer) return res.status(404).json({ error: 'Dealer not found' });
  res.json(dealer);
}));
app.get(['/fetchReviews', '/fetchReview'], asyncRoute(async (req, res) => {
  res.json(await Review.find({}).sort({ _id: -1 }).lean());
}));
app.get(['/fetchReviews/dealer/:id', '/fetchReview/dealer/:id'], asyncRoute(async (req, res) => {
  const id = numericId(req.params.id);
  if (id === null) return res.status(400).json({ error: 'Invalid dealer id' });
  res.json(await Review.find({ dealership: id }).sort({ _id: -1 }).lean());
}));
app.post(['/insert_review', '/insertReview'], asyncRoute(async (req, res) => {
  const id = numericId(req.body.dealership);
  const review = typeof req.body.review === 'string' ? req.body.review.trim() : '';
  if (id === null || !review || review.length > 5000) return res.status(400).json({ error: 'Valid dealership and review are required' });
  if (!(await Dealership.exists({ id }))) return res.status(404).json({ error: 'Dealer not found' });
  const { name, purchase, purchase_date, car_make, car_model, car_year, sentiment } = req.body;
  const saved = await Review.create({ dealership: id, review, name, purchase, purchase_date, car_make, car_model, car_year, sentiment, time: new Date().toISOString() });
  res.status(201).json(saved);
}));
app.use((err, req, res, next) => {
  console.error(err);
  res.status(500).json({ error: 'Internal server error' });
});

async function start() {
  for (let attempt = 1; attempt <= 20; attempt++) {
    try { await mongoose.connect(mongoUrl); break; }
    catch (error) {
      if (attempt === 20) throw error;
      console.log(`MongoDB not ready (attempt ${attempt}), retrying...`);
      await new Promise(resolve => setTimeout(resolve, 2000));
    }
  }
  app.listen(PORT, '0.0.0.0', () => console.log(`Express listening on port ${PORT}`));
}
start().catch(error => { console.error(error); process.exit(1); });
