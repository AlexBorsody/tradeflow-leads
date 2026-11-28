/* Synthetic records. The demo and its n8n export use the same routing function. */
const examples = [
  { id: "QD-104", source: "Missed call", contact: "permitted", owner: "desk", slot: "available", attended: false },
  { id: "QD-108", source: "Web inquiry", contact: "permitted", owner: "partner", slot: "available", attended: false },
  { id: "QD-112", source: "Waitlist", contact: "unknown", owner: "desk", slot: "available", attended: false },
  { id: "QD-116", source: "Calendar", contact: "permitted", owner: "desk", slot: "completed", attended: true }
];

function routeInquiry(record) {
  if (record.owner === "partner") return "return_to_owner";
  if (record.owner !== "desk" || record.contact !== "permitted") return "hold";
  if (record.attended === true && record.slot === "completed") return "review_attendance";
  if (record.slot === "available" && record.attended === false) return "offer_time";
  return "hold";
}

const outcomes = {
  offer_time: ["Offer a time", "Scheduling desk", "The inquiry belongs to the desk, contact is permitted and a matching time is open. An offer can go out. A reservation still needs calendar confirmation.", "Open time", "Offer"],
  return_to_owner: ["Return to owner", "Account owner", "The CRM already assigns this inquiry to the partner. Keep their conversation intact. Suppress a second message and leave the partner’s source credit in place.", "Existing owner", "Handoff"],
  hold: ["Hold outreach", "Intake desk", "The contact or booking checks are incomplete. Keep the opening available and hold the outreach until the missing evidence is resolved.", "Evidence missing", "Hold"],
  review_attendance: ["Review attendance", "Reporting desk", "The calendar marks this visit completed. Match its source and attendance to the pilot terms before it can appear on an invoice.", "Attendance logged", "Review"]
};

const recordButtons = [...document.querySelectorAll("[data-record]")];
const selectedRecord = document.querySelector("#replay-record");
const contact = document.querySelector("#permission");
const recordId = document.querySelector("#record-id");
const decision = document.querySelector("#decision");
const why = document.querySelector("#decision-why");
const rule = document.querySelector("#rule-readout");
const stage = document.querySelector("#diagram-end");
const snapshot = document.querySelector("#decision-snapshot");

function render(index, reset) {
  const example = examples[index];
  if (reset) contact.value = example.contact;
  selectedRecord.value = String(index);
  const record = { ...example, contact: contact.value };
  const action = routeInquiry(record);
  const [title, owner, detail, evidence, short] = outcomes[action];
  for (const button of recordButtons) {
    button.setAttribute("aria-pressed", String(Number(button.dataset.record) === index));
  }
  recordId.textContent = record.id + " · " + record.source;
  decision.textContent = title;
  why.textContent = detail;
  stage.textContent = title;
  snapshot.textContent = record.id + " → " + title + " · " + owner;
  rule.textContent = JSON.stringify({owner: record.owner, contact: record.contact, slot: record.slot,
    attended: record.attended, decision: action}, null, 2);
  document.querySelector("#diagram-evidence").textContent = evidence;
  document.querySelector("#desk-state").textContent = short;
  document.querySelector("#lab").dataset.outcome = action;
}

for (const button of recordButtons) {
  button.addEventListener("click", () => render(Number(button.dataset.record), true));
}
selectedRecord.addEventListener("change", () => render(Number(selectedRecord.value), true));
contact.addEventListener("change", () => render(Number(selectedRecord.value), false));

const workflow = {
  name: "Pro Booking Desk: offline routing rehearsal",
  active: false, settings: { executionOrder: "v1" },
  nodes: [
    { id: "start", name: "Run sample", type: "n8n-nodes-base.manualTrigger", typeVersion: 1,
      parameters: {}, position: [0, 0] },
    { id: "data", name: "Sample inquiries", type: "n8n-nodes-base.code", typeVersion: 2,
      parameters: { jsCode: "return " + JSON.stringify(examples, null, 2) + ".map(json => ({json}));" }, position: [220, 0] },
    { id: "route", name: "Apply booking rules", type: "n8n-nodes-base.code", typeVersion: 2,
      parameters: { jsCode: routeInquiry.toString() + "\nreturn $input.all().map(({json}) => ({json: {...json, decision: routeInquiry(json)}}));" },
      position: [440, 0] }
  ],
  connections: {
    "Run sample": {main: [[{node: "Sample inquiries", type: "main", index: 0}]]},
    "Sample inquiries": {main: [[{node: "Apply booking rules", type: "main", index: 0}]]}
  }
};
// The homepage download link was removed (owner, 2026-11-28); guard so the demo still renders without it.
const download = document.querySelector("#download-flow");
if (download) download.href = URL.createObjectURL(new Blob([JSON.stringify(workflow, null, 2)], {type: "application/json"}));
for (const el of document.querySelectorAll("[data-enhanced]")) el.hidden = false;
render(0, true);
