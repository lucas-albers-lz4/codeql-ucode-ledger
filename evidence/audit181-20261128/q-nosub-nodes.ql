/**
 * @name Audit181 substitutions without CFG nodes
 * @description Lists substitution expressions lacking a dataflow value node.
 * @kind problem
 * @problem.severity recommendation
 * @id ucode/extractor-smoke/audit181-no-node-subs
 * @tags testing
 */
import codeql.files.FileSystem
import codeql.ucode.AST
import codeql.ucode.DataFlow
private import codeql.ucode.ast.internal.AstNodes

from TemplateSubstitutionExpression e
where not exists(DataFlow::ExprNode n |
    toTreeSitter(n.getExprNode().getAstNode()) = e.getRawAstNode())
select e.getExpressionKind(), e.getLocation().getFile().getRelativePath(),
  e.getLocation().getStartLine(), e.toString()
