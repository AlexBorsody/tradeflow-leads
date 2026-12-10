const countsForm = document.querySelector('#tour-counts');
const results = countsForm.querySelector('output');

function summarizeTours() {
  const fields = [...countsForm.querySelectorAll('input')];
  if (fields.some(field => !field.validity.valid)) {
    results.textContent = 'Enter a whole number from 0 to 999,999 for each stage.';
    return;
  }
  const [inquiries, booked, attended] = fields.map(field => field.valueAsNumber);
  if (booked > inquiries || attended > booked) {
    results.textContent = 'Booked households must fit within inquiries, and attended households must fit within bookings.';
    return;
  }
  const booking = inquiries ? `${booked} of ${inquiries} households booked (${Math.round(100 * booked / inquiries)}%).` : 'No inquiries in this group.';
  const attendance = booked ? `${attended} of ${booked} attended (${Math.round(100 * attended / booked)}%). ${booked - attended} bookings had no attended first tour by the review date.` : 'There are no booked tours to review.';
  results.textContent = booking + ' ' + attendance;
}
countsForm.addEventListener('submit', event => event.preventDefault());
countsForm.addEventListener('input', summarizeTours);
