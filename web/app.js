"use strict";
const $ = id => document.getElementById(id);
const value = id => $(id).value;

function promptModule({form, output, error, status, inputs, sample, reset, example, generate}) {
  const copy = document.querySelector('[data-copy="' + output + '"]');
  let revision = 0;
  function invalidate() {
    revision++;
    $(output).value = "";
    $(error).textContent = "";
    $(status).textContent = "";
    copy.disabled = true;
  }
  function clear() {
    inputs.forEach(id => { $(id).value = ""; });
    invalidate();
  }
  $(form).addEventListener("submit", event => {
    event.preventDefault();
    invalidate();
    try {
      $(output).value = generate();
      copy.disabled = false;
    } catch (err) { $(error).textContent = err.message; }
  });
  inputs.forEach(id => $(id).addEventListener("input", invalidate));
  $(sample).addEventListener("click", () => {
    inputs.forEach((id, index) => { $(id).value = example[index]; });
    invalidate();
  });
  $(reset).addEventListener("click", clear);
  copy.addEventListener("click", async () => {
    if (!$(output).value) return;
    const ticket = ++revision;
    const text = $(output).value;
    $(status).textContent = "";
    try {
      await navigator.clipboard.writeText(text);
      if (ticket === revision) $(status).textContent = "Copied. Review before pasting.";
    } catch {
      if (ticket === revision) {
        $(output).focus();
        $(output).select();
        $(status).textContent = "Copy manually with your keyboard.";
      }
    }
  });
  return { clear };
}
const customer = promptModule({
  form:"customer", output:"customerOutput", error:"customerError", status:"customerCopyStatus",
  inputs:["question","facts"], sample:"sampleCustomer", reset:"resetCustomer",
  example:["Can I pick up Saturday?", "FICTIONAL Cedar Lane Repairs: Mon–Fri 9–5. Saturday hours and prices unknown. Staff confirm appointments."],
  generate:()=>Toolkit.inquiry(value("question"),value("facts"))
});
const operations = promptModule({
  form:"operations", output:"opsOutput", error:"opsError", status:"opsCopyStatus",
  inputs:["notes"], sample:"sampleOps", reset:"resetOps",
  example:["FICTIONAL workshop: AI customer replies. Coordinator: facilitator. Date and venue TBD. Confirm venue, invite participants, prepare sanitized examples."],
  generate:()=>Toolkit.operations(value("notes"))
});
const metricFields = ["before","after","frequency","rate","cost"];
const money = n => new Intl.NumberFormat("en-US",{style:"currency",currency:"USD"}).format(n);
const fmt = n => new Intl.NumberFormat("en-US",{maximumFractionDigits:2}).format(n);
function clearResults() {
  $("results").replaceChildren();
  $("metricError").textContent = "";
}
function clearMetrics() {
  metricFields.forEach(id => { $(id).value = ""; });
  clearResults();
}
$("metrics").addEventListener("submit", event => {
  event.preventDefault();
  clearResults();
  try {
    const m = Toolkit.metrics(...metricFields.map(value));
    for (const [label, result] of [["Minutes saved/task",fmt(m.saved)],["Time reduction",m.percent===null?"N/A":fmt(m.percent)+"%"],["Monthly hours saved",fmt(m.hours)],["Estimated monthly labor value",money(m.gross)],["Estimated net monthly value",money(m.net)]]) {
      const dt = document.createElement("dt"), dd = document.createElement("dd");
      dt.textContent = label;
      dd.textContent = result;
      $("results").append(dt,dd);
    }
  } catch (err) { $("metricError").textContent = err.message; }
});
$("metrics").addEventListener("input",clearResults);
$("resetMetrics").addEventListener("click",()=>{
  metricFields.forEach(id=>{ $(id).value=$(id).defaultValue; });
  clearResults();
});
$("clearMetrics").addEventListener("click",clearMetrics);
$("clearAll").addEventListener("click",()=>{
  customer.clear();
  operations.clear();
  clearMetrics();
  $("status").textContent="Page inputs and outputs cleared. Your system clipboard is not cleared.";
});
document.addEventListener("input",()=>{ $("status").textContent=""; });
