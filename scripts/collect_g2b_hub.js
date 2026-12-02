#!/usr/bin/env node
// Collect 조달데이터허브 (data.g2b.go.kr) 오픈API 목록/상세 by browsing the site's own UI.
//
// The hub is a WebSquare single-page app that only renders in Chrome/Edge-class browsers,
// so this script drives Playwright's Chromium: it opens 데이터이용안내 > 오픈API 목록,
// searches each service by name, opens its 상세, selects every 상세기능 and clicks the
// 요청변수 / 출력결과 / 샘플URL / 메세지 tabs, saving the JSON those screens load.
// Output: CAPTURE_DIR/list.json and CAPTURE_DIR/hub_<oapiSrvcNo>.json (raw, not committed).
// Convert with scripts/convert_g2b_hub_capture.py, which drops sample values.
//
// Usage: node scripts/collect_g2b_hub.js CAPTURE_DIR [oapiSrvcNo ...]
// Existing hub_<no>.json files are skipped; delete one to collect it again.

const sleep = ms => new Promise(r => setTimeout(r, ms));
async function loadHome(b, store) {
  for (let t = 0; t < 8; t++) {
    const ctx = await b.newContext({ locale: 'ko-KR', viewport: { width: 1400, height: 1000 } });
    const page = await ctx.newPage();
    page.on('response', async r => {
      const u = r.url(); if (!/\/ai\/ais\/aisc\/|UntyAtchFileList/.test(u)) return;
      let body = ''; try { body = await r.text(); } catch (e) {}
      store.push({ url: u, post: r.request().postData() || '', status: r.status(), body, at: Date.now() });
    });
    for (let i = 0; i < 4; i++) { const r = await page.goto('https://data.g2b.go.kr/', { waitUntil: 'load', timeout: 90000 }).catch(() => null); if (r && r.status() < 400) break; await sleep(3000); }
    try { await page.waitForFunction(() => document.body.innerText.includes('조달데이터허브 소개'), null, { timeout: 40000 }); await sleep(2000); return { ctx, page }; }
    catch (e) { await ctx.close(); }
  }
  throw new Error('home failed');
}
async function openList(page) {
  for (let i = 0; i < 4; i++) {
    try {
      await page.getByText('데이터이용안내', { exact: true }).first().hover();
      await sleep(800);
      const w = page.waitForResponse(r => r.url().includes('selectOapiLst') && r.status() === 200, { timeout: 30000 });
      w.catch(() => {});
      await page.locator('a', { hasText: /^오픈API 목록$/ }).filter({ visible: true }).first().click({ timeout: 10000 });
      await w; await sleep(1500); return;
    } catch (e) { await sleep(3000); }
  }
  throw new Error('openList failed');
}

const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');

const OUT = process.argv[2];
const ONLY = process.argv.slice(3);
const decode = s => String(s || '').replace(/&#40;/g, '(').replace(/&#41;/g, ')').replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const TABS = [['요청변수', 'selectOapiFtreDmndVrbl'], ['출력결과', 'selectOapiFtreOtptRslt'], ['샘플URL', 'selectOapiFtreExmUrl'], ['메세지', 'selectOapiFtreMsge']];
function pick(store, ep, sqno, since) {
  const hits = store.filter(s => s.status === 200 && s.url.includes(ep) && s.at >= since && (sqno == null || new RegExp(`"oapiFtreSqno":"?${sqno}"?[,}]`).test(s.post)));
  for (let i = hits.length - 1; i >= 0; i--) { try { return JSON.parse(hits[i].body); } catch (e) {} }
  return null;
}
async function waitFor(store, ep, sqno, since, ms = 20000) {
  const end = Date.now() + ms;
  while (Date.now() < end) { const r = pick(store, ep, sqno, since); if (r) return r; await sleep(300); }
  return null;
}
async function crawlService(page, store, srvc) {
  await page.fill('#mf_wfm_container_ibxSrvcNm', decode(srvc.oapiSrvcNm));
  let since = Date.now();
  await page.click('#mf_wfm_container_btnS0001');
  await waitFor(store, 'selectOapiLst', null, since);
  await sleep(1000);
  since = Date.now();
  await page.getByText(decode(srvc.oapiSrvcNm), { exact: true }).filter({ visible: true }).first().click({ force: true, timeout: 15000 });
  const dtl = await waitFor(store, 'selectOapiDtl.do', null, since, 30000);
  if (!dtl) throw new Error('no detail');
  await sleep(2500);
  const files = pick(store, 'UntyAtchFileList', null, since);
  const out = { service_list_row: srvc, detail: dtl.result, attachments: files, functions: [] };
  for (const f of dtl.result.ftre) {
    const sq = f.oapiFtreSqno; const rec = { oapiFtreSqno: sq, oapiFtreNm: f.oapiFtreNm };
    let s0 = Date.now();
    const idx = dtl.result.ftre.indexOf(f);
    if (idx !== 0) {
      await page.locator(`#mf_wfm_container_rdxOapiDtlFtre_input_${idx}`).click({ force: true, timeout: 10000 });
      rec.info = (await waitFor(store, 'selectOapiFtreInfo', sq, s0)) ?.result || null;
      if (!rec.info) {
        const s1 = Date.now();
        await page.locator(`#mf_wfm_container_rdxOapiDtlFtre_input_${idx === 0 ? 1 : 0}`).click({ force: true, timeout: 10000 }).catch(() => {});
        await sleep(1500);
        await page.locator(`#mf_wfm_container_rdxOapiDtlFtre_input_${idx}`).click({ force: true, timeout: 10000 }).catch(() => {});
        rec.info = (await waitFor(store, 'selectOapiFtreInfo', sq, s1)) ?.result || null;
      }
    } else {
      rec.info = (pick(store, 'selectOapiFtreInfo', sq, since)) ?.result || null;
    }
    for (const [tab, ep] of TABS) {
      let r = null;
      for (let k = 0; k < 3 && !r; k++) {
        const t0 = Date.now();
        if (k > 0) { await page.locator('a', { hasText: /^API 기능정보$/ }).filter({ visible: true }).first().click({ force: true, timeout: 5000 }).catch(() => {}); await sleep(800); }
        await page.locator('a', { hasText: new RegExp('^' + tab + '$') }).filter({ visible: true }).first().click({ force: true, timeout: 10000 }).catch(() => {});
        r = await waitFor(store, ep, sq, t0, 10000);
      }
      if (!r) r = pick(store, ep, sq, s0);
      rec[ep] = r ? r.result : null;
    }
    out.functions.push(rec);
    await page.locator('a', { hasText: /^API 기능정보$/ }).filter({ visible: true }).first().click({ force: true, timeout: 5000 }).catch(() => {});
    await sleep(500);
  }
  return out;
}
process.on('unhandledRejection', e => console.log('unhandled', String(e).slice(0, 120)));
(async () => {
  const b = await chromium.launch(); const store = [];
  let { ctx, page } = await loadHome(b, store);
  let since = Date.now(); await openList(page);
  // page size 50 to get every service in one list response
  await page.selectOption('#mf_wfm_container_sbxPageSize', { label: '50' }).catch(() => {});
  since = Date.now(); await page.click('#mf_wfm_container_btnAplcn').catch(() => {});
  let lst = await waitFor(store, 'selectOapiLst', null, since, 20000) || pick(store, 'selectOapiLst', null, 0);
  const services = lst.result; fs.writeFileSync(path.join(OUT, 'list.json'), JSON.stringify(lst, null, 1));
  console.log('services', services.length);
  for (const srvc of services) {
    const file = path.join(OUT, `hub_${srvc.oapiSrvcNo}.json`);
    if (ONLY.length && !ONLY.includes(srvc.oapiSrvcNo)) continue;
    if (fs.existsSync(file)) continue;
    for (let attempt = 0; attempt < 3; attempt++) {
      try {
        await openList(page);
        const res = await crawlService(page, store, srvc);
        fs.writeFileSync(file, JSON.stringify(res, null, 1));
        const miss = res.functions.filter(f => !f.info || !f.selectOapiFtreDmndVrbl || !f.selectOapiFtreOtptRslt).length;
        console.log(srvc.oapiSrvcNo, decode(srvc.oapiSrvcNm), 'functions', res.functions.length, 'incomplete', miss);
        store.length = 0; break;
      } catch (e) {
        console.log('retry', srvc.oapiSrvcNo, e.message.slice(0, 120));
        await ctx.close().catch(() => {}); ({ ctx, page } = await loadHome(b, store));
      }
    }
  }
  await b.close();
})();
