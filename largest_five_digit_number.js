
function largest_five_digit(digits) {
  let fiveDigitNumbers = [];
  console.log("number:",digits)

  for (let i=0;i<=digits.length - 5;i++) {
    const seq = digits.slice(i,5 + i)
    fiveDigitNumbers.push(seq);
  }

  return getMaximumNumber(fiveDigitNumbers.map(x => Number(x)))
}

function getMaximumNumber(array) {
  let max = array[0];
  for (let i=0;i<array.length;i++) {
    if (array[i] > max) {
      max = array[i]
    }
  }
  return max

}

console.log(largest_five_digit("1234567890"));
