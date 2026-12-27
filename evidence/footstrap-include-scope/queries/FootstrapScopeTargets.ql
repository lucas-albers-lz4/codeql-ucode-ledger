import codeql.ucode.MarkupBridge
import codeql.ucode.ast.internal.TreeSitter

from UcodeMarkup::CallExpression call, UcodeMarkup::Markup root
where
  call.getFunction().(UcodeMarkup::Identifier).getValue() = "include" and
  resolvedIncludeRoot(call.getArguments().getChild(0), root)
select call, call.getLocation().getFile().getRelativePath(), call.getLocation().getStartLine(),
  call.getLocation().getStartColumn(), root.getLocation().getFile().getRelativePath()
