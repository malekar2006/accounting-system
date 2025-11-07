\
/*
gen_owner_user.js
Node.js script to generate a bcrypt hash for the owner's password and print an INSERT statement.
USAGE (locally, on a secure machine):
  1) npm install bcrypt
  2) node gen_owner_user.js
SECURITY: Do NOT commit this file with the real plaintext password to public repos.
*/
const bcrypt = require('bcrypt');
const password = 'Mqam1977@#$&*'; // Provided by you. Run this locally only.
const saltRounds = 12;

bcrypt.hash(password, saltRounds).then(hash => {
  console.log('--- COPY the following INSERT INTO to your SQL migration (replace as needed) ---\\n');
  console.log("INSERT INTO users (id, username, full_name, email, password_hash, role_id, is_super_owner, created_at)");
  console.log("VALUES (gen_random_uuid(), 'malek2025', 'مالك النظام', 'owner@example.com', '" + hash + "', (SELECT id FROM roles WHERE name='system_owner' LIMIT 1), true, now());");
  console.log('\\n--- HASH (for your records) ---\\n' + hash + '\\n');
}).catch(err => {
  console.error('Error generating hash:', err);
});
