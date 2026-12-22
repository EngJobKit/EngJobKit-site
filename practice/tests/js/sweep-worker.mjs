// One of sweep.mjs's workers: a toolchain of its own, checking one problem at a time.
import { parentPort, workerData } from "node:worker_threads";

import { toolchain } from "./harness.mjs";
import { check } from "./sweep.mjs";

const { language } = workerData;
let tc = null;
parentPort.on("message", async ({ kind, item }) => {
  try {
    tc ??= await toolchain(language);
    parentPort.postMessage({ wrong: await check(kind, tc, language, item) });
  } catch (err) {
    parentPort.postMessage({ error: `${item.id}: ${err?.stack ?? err}` });
  }
});
