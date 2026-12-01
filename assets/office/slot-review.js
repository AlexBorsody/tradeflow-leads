/* Synthetic two-day comparison. The browser and n8n use the same function. */
const cases = [
  { key: "moved", thursday: "Moved customer attended", friday: "Empty", usualVisits: 1, keptVisits: 1, deskCost: 15, contribution: 150 },
  { key: "refilled", thursday: "Moved customer attended", friday: "New customer attended", usualVisits: 1, keptVisits: 2, deskCost: 15, contribution: 150 },
  { key: "native", thursday: "Native waitlist customer attended", friday: "Original customer attended", usualVisits: 2, keptVisits: 2, deskCost: 0, contribution: 150 },
  { key: "pending", thursday: "Moved customer attended", friday: "Check-in pending", usualVisits: 1, keptVisits: null, deskCost: 15, contribution: 150 }
];

function compareSlots(row) {
  // A missing outcome must remain unknown when the report is replayed.
  if (![row.usualVisits, row.keptVisits].every(n => Number.isInteger(n) && n >= 0 && n <= 2)
      || ![row.contribution, row.deskCost].every(n => Number.isFinite(n) && n >= 0)) {
    return { additionalVisits: null, netDollars: null };
  }
  const additionalVisits = row.keptVisits - row.usualVisits;
  return { additionalVisits, netDollars: additionalVisits * row.contribution - row.deskCost };
}

const reasons = {
  moved: "One customer attended across the two days, just as originally booked.",
  refilled: "Two customers attended where one was originally booked.",
  native: "The existing software filled Thursday. Both visits would have happened without the desk.",
  pending: "A booking is on the calendar. Keep the result open until the check-in is confirmed."
};

const picker = document.querySelector("#slot-case");
function renderCase() {
  const row = cases.find(candidate => candidate.key === picker.value);
  const { additionalVisits, netDollars } = compareSlots(row);
  document.querySelector("#slot-thu").textContent = row.thursday;
  document.querySelector("#slot-fri").textContent = row.friday;
  document.querySelector("#slot-delta").textContent = additionalVisits === null
    ? "Attendance pending" : additionalVisits + " additional " + (additionalVisits === 1 ? "visit" : "visits");
  let detail = reasons[row.key];
  if (netDollars !== null) {
    detail += " Net contribution after desk costs: " + new Intl.NumberFormat("en-US", {
      style: "currency", currency: "USD", maximumFractionDigits: 0
    }).format(netDollars) + ".";
  }
  document.querySelector("#slot-detail").textContent = detail;
}

const workflow = {
  name: "Pro Booking Desk · Two-day calendar review", active: false, settings: { executionOrder: "v1" },
  nodes: [
    { id: "sample-trigger", name: "Run fictional week", type: "n8n-nodes-base.manualTrigger", typeVersion: 1,
      position: [0, 0], parameters: {} },
    { id: "sample-records", name: "Two-day scenarios", type: "n8n-nodes-base.code", typeVersion: 2,
      position: [220, 0], parameters: { jsCode: "return " + JSON.stringify(cases) + ".map(json => ({json}));" } },
    { id: "sample-comparison", name: "Compare attended visits", type: "n8n-nodes-base.code", typeVersion: 2,
      position: [440, 0], parameters: { jsCode: compareSlots.toString() + "\nreturn $input.all().map(({json}) => ({json: {...json, ...compareSlots(json)}}));" } }
  ],
  connections: {
    "Run fictional week": { main: [[{ node: "Two-day scenarios", type: "main", index: 0 }]] },
    "Two-day scenarios": { main: [[{ node: "Compare attended visits", type: "main", index: 0 }]] }
  }
};
const fileLink = document.querySelector("#download-slot");
fileLink.href = URL.createObjectURL(new Blob([JSON.stringify(workflow, null, 2)], { type: "application/json" }));
fileLink.hidden = false;
picker.closest("label").hidden = false;
picker.addEventListener("change", renderCase);
renderCase();
