const fs = require('fs');
const raw = fs.readFileSync('/Users/rahulbhatnagar/.claude/projects/-Users-rahulbhatnagar-pluang-sf-analysis/0c99158d-21c9-447a-b5ed-14b8887fb148/tool-results/ba2af31.txt', 'utf8');
const jsonStr = raw.substring(raw.indexOf('{'));
const data = JSON.parse(jsonStr);
const records = data.result.records;

const weeks = {};
for (const r of records) {
  const key = r.yr + '-W' + String(r.wk).padStart(2, '0');
  if (!weeks[key]) weeks[key] = { total: 0 };
  const origin = r.Origin || 'null';
  weeks[key][origin] = (weeks[key][origin] || 0) + r.cnt;
  weeks[key].total += r.cnt;
}

const weekDates = {
  '2025-W40': 'Oct 6', '2025-W41': 'Oct 13', '2025-W42': 'Oct 20', '2025-W43': 'Oct 27',
  '2025-W44': 'Nov 3', '2025-W45': 'Nov 10', '2025-W46': 'Nov 17', '2025-W47': 'Nov 24',
  '2025-W48': 'Dec 1', '2025-W49': 'Dec 8', '2025-W50': 'Dec 15', '2025-W51': 'Dec 22',
  '2025-W52': 'Dec 29', '2026-W01': 'Jan 5', '2026-W02': 'Jan 12', '2026-W03': 'Jan 19', '2026-W04': 'Jan 26',
};

const sorted = Object.keys(weeks).sort();
console.log('Week     | Total | Email(comb) | LiveChat | InApp  | Phone  | L1Agent | HClinked | PlayStore | Insta');
console.log('-'.repeat(110));

const trendData = [];

for (const wk of sorted) {
  const w = weeks[wk];
  const t = w.total;
  const emailComb = (w.Email || 0) + (w.EmailCase || 0);
  const hcLinked = (w['Help Center'] || 0) + (w['Live Chatbot Case'] || 0) + (w.Chatbot || 0);
  const liveChat = w['Live Chat'] || 0;
  const inApp = w['In-App'] || 0;
  const phone = w.Phone || 0;
  const l1 = w['L1 Agent'] || 0;
  const ps = w['Play Store'] || 0;
  const ig = w.Instagram || 0;

  const pct = v => (v / t * 100).toFixed(1);
  const label = weekDates[wk] || wk;

  console.log(
    `${label.padEnd(8)} | ${String(t).padStart(5)} | ${pct(emailComb).padStart(10)}% | ${pct(liveChat).padStart(7)}% | ${pct(inApp).padStart(5)}% | ${pct(phone).padStart(5)}% | ${pct(l1).padStart(6)}% | ${pct(hcLinked).padStart(7)}% | ${pct(ps).padStart(8)}% | ${pct(ig).padStart(5)}%`
  );

  trendData.push({
    week: label,
    emailComb: parseFloat(pct(emailComb)),
    liveChat: parseFloat(pct(liveChat)),
    inApp: parseFloat(pct(inApp)),
    phone: parseFloat(pct(phone)),
    l1Agent: parseFloat(pct(l1)),
    hcLinked: parseFloat(pct(hcLinked)),
  });
}

console.log('\n\n// For channelsData.js weeklyTrend:');
console.log('weeklyTrend: [');
for (const t of trendData) {
  console.log(`  { week: '${t.week}', emailComb: ${t.emailComb}, liveChat: ${t.liveChat}, inApp: ${t.inApp}, phone: ${t.phone}, l1Agent: ${t.l1Agent}, hcLinked: ${t.hcLinked} },`);
}
console.log('],');
