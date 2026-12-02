let input = `
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
`

let ids = input.trim().split("\n").map(x => {
  return Number(x) 
});

function getMostOftenIds(ids) {
  let idMap = new Map()

  
  for (let i=0;i<ids.length;i++) {
    idMap.set(ids[i],0)
  }
  for (let x=0;x<ids.length;x++) {
    let count = idMap.get(ids[x])
    idMap.set(ids[x],count+ 1)
  }
  
  return [...idMap].sort((a,b) => b[1] - a[1]).slice(0,3).map(x => x[0])
}



function multiplyIds(top_three_list) {
  return top_three_list.reduce((a,b) => a * b)
}

console.log(multiplyIds(getMostOftenIds(ids)))
