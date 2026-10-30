document.querySelector('.js-name')
 .innerHTML = `
  <p>Ojewole Darasimi</p>
`;

let cost = 300;
let tax = 0.1 * cost;
let pay = cost + tax;

function whole(num) {
  return Math.ceil(num)
}

document.querySelector('.js-pay').textContent = `AMOUNT TO PAY`
