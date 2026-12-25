const mongoose = require('mongoose');
const reviewSchema = new mongoose.Schema({
  id: { type: Number, unique: true, sparse: true },
  dealership: { type: Number, required: true, index: true },
  name: { type: String, default: '' },
  review: { type: String, required: true },
  time: { type: String, default: '' },
  purchase: { type: Boolean, default: false },
  purchase_date: { type: String, default: '' },
  car_make: { type: String, default: '' },
  car_model: { type: String, default: '' },
  car_year: Number,
  sentiment: String
}, { strict: false, versionKey: false });
module.exports = mongoose.model('Review', reviewSchema);
