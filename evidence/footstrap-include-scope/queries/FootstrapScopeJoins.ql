import codeql.ucode.MarkupBridge
import codeql.ucode.ast.internal.TreeSitter

from UcodeMarkup::Markup parent, UcodeMarkup::Markup child, string name
where includeScopeJoin(parent, child, name)
select parent, child, parent.getLocation().getFile().getRelativePath(),
  child.getLocation().getFile().getRelativePath(), name
