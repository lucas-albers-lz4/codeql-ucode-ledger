import codeql.ucode.ast.internal.TreeSitter

from UcodeMarkup::CallExpression call, UcodeMarkup::Object scope, UcodeMarkup::AstNode field,
  string name, string shape
where
  call.getFunction().(UcodeMarkup::Identifier).getValue() = "include" and
  scope = call.getArguments().getChild(1) and field = scope.getChild(_) and
  (
    name = field.(UcodeMarkup::Pair).getKey().(UcodeMarkup::PropertyIdentifier).getValue() and
    shape = "named"
    or
    name = field.(UcodeMarkup::ShorthandPropertyIdentifier).getValue() and
    shape = "shorthand"
  )
select field, call.getLocation().getFile().getRelativePath(), call.getLocation().getStartLine(),
  call.getLocation().getStartColumn(), name, shape
