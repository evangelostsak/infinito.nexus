const infra = require("../config.local/infra.example.js");

const { CRYPTPAD_BIND_HOST, CRYPTPAD_MAIN_ORIGIN, CRYPTPAD_SANDBOX_ORIGIN } = process.env;

// CPAD_MAIN_DOMAIN binds every server to 0.0.0.0 after this file is read, so a dual-stack container starts without it.
if (CRYPTPAD_BIND_HOST) {
  Object.assign(infra.public, {
    httpHost: CRYPTPAD_BIND_HOST,
    origin: CRYPTPAD_MAIN_ORIGIN,
    sandboxOrigin: CRYPTPAD_SANDBOX_ORIGIN,
  });
}

module.exports = infra;
