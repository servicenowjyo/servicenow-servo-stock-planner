"use strict";
// One observation per complete week, for one grade and pack size.
function predict(history, orders, method) {
  const recent = history.slice(-4);
  const mean = (a) => a.reduce((sum, n) => sum + n, 0) / a.length;
  if (method === "average") return mean(recent.map(row => row.demand));
  const x = history.map(row => row.orders), y = history.map(row => row.demand);
  const mx = mean(x), my = mean(y);
  const variance = x.reduce((s,v) => s + (v-mx)**2, 0);
  if (!variance) return predict(history, orders, "average");
  const slope = x.reduce((s,v,i) => s + (v-mx)*(y[i]-my), 0) / variance;
  return Math.max(0, my + slope * (orders-mx));
}
function plan(history, input) {
  const valid = n => Number.isSafeInteger(n) && n >= 0 && n <= 1000000;
  if (history.length < 8 || !history.every(r => valid(r.orders) && valid(r.demand)))
    throw Error("Enter at least eight complete weeks, oldest first. Use whole packs.");
  if (!["orders","stock","incoming","buffer","carton","cost"].every(k => valid(input[k])) || !input.carton)
    throw Error("Use whole non-negative numbers and at least one pack per carton.");
  const errors = {average: 0, regression: 0};
  for (let i=history.length-4; i<history.length; i++) {
    for (const method of Object.keys(errors))
      errors[method] += Math.abs(predict(history.slice(0,i),history[i].orders,method)-history[i].demand)/4;
  }
  const orders = history.map(r => r.orders);
  const inRange = input.orders >= Math.min(...orders) && input.orders <= Math.max(...orders);
  const method = inRange && errors.regression < errors.average ? "regression" : "average";
  const demand = Math.max(input.orders, Math.ceil(predict(history,input.orders,method)));
  const gap = Math.max(0,demand+input.buffer-input.stock-input.incoming);
  const cartons = Math.ceil(gap/input.carton);
  return {method,errors,demand,gap,cartons,packs:cartons*input.carton,spend:cartons*input.carton*input.cost};
}
if (typeof module !== "undefined") module.exports = {plan};
