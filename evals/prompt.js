function stripFrontmatter(text) {
  return String(text || "").replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n*/, "").trim();
}

module.exports = async function ({ vars }) {
  const parts = [stripFrontmatter(vars.skill_body)];
  if (vars.reference_body) {
    parts.push(stripFrontmatter(vars.reference_body));
  }
  return [
    { role: "system", content: parts.filter(Boolean).join("\n\n") },
    { role: "user", content: String(vars.user_prompt || "") },
  ];
};
