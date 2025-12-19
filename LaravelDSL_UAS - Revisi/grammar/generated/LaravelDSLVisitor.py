# Generated from LaravelDSL.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .LaravelDSLParser import LaravelDSLParser
else:
    from LaravelDSLParser import LaravelDSLParser

# This class defines a complete generic visitor for a parse tree produced by LaravelDSLParser.

class LaravelDSLVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by LaravelDSLParser#start_rule.
    def visitStart_rule(self, ctx:LaravelDSLParser.Start_ruleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#resource_block.
    def visitResource_block(self, ctx:LaravelDSLParser.Resource_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#resource_body.
    def visitResource_body(self, ctx:LaravelDSLParser.Resource_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#model_block.
    def visitModel_block(self, ctx:LaravelDSLParser.Model_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#model_body.
    def visitModel_body(self, ctx:LaravelDSLParser.Model_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#relation_def.
    def visitRelation_def(self, ctx:LaravelDSLParser.Relation_defContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#relation_type.
    def visitRelation_type(self, ctx:LaravelDSLParser.Relation_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#controller_block.
    def visitController_block(self, ctx:LaravelDSLParser.Controller_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#controller_body.
    def visitController_body(self, ctx:LaravelDSLParser.Controller_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#migration_block.
    def visitMigration_block(self, ctx:LaravelDSLParser.Migration_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#migration_body.
    def visitMigration_body(self, ctx:LaravelDSLParser.Migration_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#migration_field.
    def visitMigration_field(self, ctx:LaravelDSLParser.Migration_fieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#field_options.
    def visitField_options(self, ctx:LaravelDSLParser.Field_optionsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#option_item.
    def visitOption_item(self, ctx:LaravelDSLParser.Option_itemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#request_block.
    def visitRequest_block(self, ctx:LaravelDSLParser.Request_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#request_body.
    def visitRequest_body(self, ctx:LaravelDSLParser.Request_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#route_block.
    def visitRoute_block(self, ctx:LaravelDSLParser.Route_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#route_body.
    def visitRoute_body(self, ctx:LaravelDSLParser.Route_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#factory_block.
    def visitFactory_block(self, ctx:LaravelDSLParser.Factory_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#factory_body.
    def visitFactory_body(self, ctx:LaravelDSLParser.Factory_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#seeder_block.
    def visitSeeder_block(self, ctx:LaravelDSLParser.Seeder_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#seeder_body.
    def visitSeeder_body(self, ctx:LaravelDSLParser.Seeder_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#service_block.
    def visitService_block(self, ctx:LaravelDSLParser.Service_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#service_body.
    def visitService_body(self, ctx:LaravelDSLParser.Service_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#view_block.
    def visitView_block(self, ctx:LaravelDSLParser.View_blockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#view_body.
    def visitView_body(self, ctx:LaravelDSLParser.View_bodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#list_value.
    def visitList_value(self, ctx:LaravelDSLParser.List_valueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LaravelDSLParser#value.
    def visitValue(self, ctx:LaravelDSLParser.ValueContext):
        return self.visitChildren(ctx)



del LaravelDSLParser