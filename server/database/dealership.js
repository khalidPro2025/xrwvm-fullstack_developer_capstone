const mongoose = require('mongoose');
const dealershipSchema = new mongoose.Schema({
  id: { type: Number, required: true, unique: true },
  full_name: { type: String, default: '' },
  short_name: { type: String, default: '' },
  city: { type: String, default: '' },
  state: { type: String, required: true },
  st: { type: String, default: '' },
  address: { type: String, default: '' },
  zip: { type: String, default: '' },
  lat: Number,
  long: Number
}, { strict: false, versionKey: false });
module.exports = mongoose.model('Dealership', dealershipSchema);
