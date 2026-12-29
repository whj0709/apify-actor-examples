// Node.js 20+. No dependencies. No network access unless you pass --run.
import { readFile } from 'node:fs/promises';
const actors = new Map([
  ['pagespeed', '976rkQxOh0wfliMWk'],
  ['download', '3ZEyFvG4VeibGnPZb'],
]);
const [job, flag, ...rest] = process.argv.slice(2);
if (!actors.has(job) || (flag !== undefined && flag !== '--run') || rest.length) {
  console.error('Usage: node examples/try_example.mjs pagespeed|download [--run]');
  process.exit(2);
}
const input = JSON.parse(await readFile(new URL('./' + job + '.json', import.meta.url), 'utf8'));
if (!flag) {
  console.log('Offline preview. No request sent.');
  console.log(JSON.stringify(input, null, 2));
} else {
  const token = process.env.APIFY_TOKEN;
  if (!token) throw new Error('Set APIFY_TOKEN in your environment.');
  const url = new URL('https://api.apify.com/v2/actors/' + actors.get(job) + '/runs');
  url.searchParams.set('maxTotalChargeUsd', '0.01');
  const response = await fetch(url, {
    method: 'POST', redirect: 'error', signal: AbortSignal.timeout(30000),
    headers: {Authorization: 'Bearer ' + token, 'Content-Type': 'application/json'},
    body: JSON.stringify(input)
  });
  if (!response.ok) throw new Error('HTTP ' + response.status + '. Check Console before retrying.');
  const { data } = await response.json();
  if (!data?.id) throw new Error('Run ID unavailable. Check Console before retrying.');
  console.log(data.status, 'https://console.apify.com/actors/runs/' + data.id);
}
