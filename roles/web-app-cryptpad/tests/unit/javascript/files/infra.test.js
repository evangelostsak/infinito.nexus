const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const PROJECT_ROOT = path.resolve(__dirname, "../../../../../..");
const SOURCE = fs.readFileSync(path.join(PROJECT_ROOT, "roles/web-app-cryptpad/files/javascript/infra.js"), "utf8");
const EXAMPLE = { origin: "http://localhost:3000", sandboxOrigin: "http://localhost:3001", httpHost: "localhost", httpPort: 3000 };

/**
 * Args:
 *   env: environment of the container.
 *
 * Returns:
 *   The public settings CryptPad gets when its image ships EXAMPLE.
 */
function publicSettings(env) {
  const module = { exports: {} };
  vm.runInNewContext(SOURCE, { module, process: { env }, require: () => ({ public: { ...EXAMPLE } }) });
  return { ...module.exports.public };
}

test("without a bind host the settings of the image stay as they are", () => {
  assert.deepEqual(publicSettings({}), EXAMPLE);
});

test("a bind host serves both origins on it and keeps the port", () => {
  const settings = publicSettings({
    CRYPTPAD_BIND_HOST: "::",
    CRYPTPAD_MAIN_ORIGIN: "https://pad.example.test",
    CRYPTPAD_SANDBOX_ORIGIN: "https://sandbox.example.test",
  });
  assert.deepEqual(settings, {
    origin: "https://pad.example.test",
    sandboxOrigin: "https://sandbox.example.test",
    httpHost: "::",
    httpPort: 3000,
  });
});
