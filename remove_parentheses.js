function removeParentheses(s){
  let depth = 0
  let text = ""
  for (let i=0;i<s.length;i++) {
    if (s[i] == "(") {
      depth += 1
    }else if (s[i] == ")") {
      depth -= 1
    }
    if (depth == 0 && s[i] != ")") {
      text += s[i]
    }
  }
  return text;
  
}

console.log(removeParentheses(""))
