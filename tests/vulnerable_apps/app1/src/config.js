// ⚠️ VULNERABLE: secret key hardcoded directly in source
const config = {
  stripeSecretKey: "sk_test_FAKEFAKEFAKE000000000000000000",
  supabaseUrl: "https://fake-project-ref.supabase.co",
  supabaseAnonKey: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.FAKE.FAKE",
};

const dbPassword = "FakePass123!";
module.exports = config;