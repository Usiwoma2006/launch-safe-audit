// ✅ SECURE: secrets read from environment, never committed
const config = {
  stripeSecretKey: process.env.STRIPE_SECRET_KEY,
  supabaseUrl: process.env.SUPABASE_URL,
  supabaseAnonKey: process.env.SUPABASE_ANON_KEY,
};

if (!config.stripeSecretKey) {
  throw new Error("STRIPE_SECRET_KEY is not set");
}

module.exports = config;