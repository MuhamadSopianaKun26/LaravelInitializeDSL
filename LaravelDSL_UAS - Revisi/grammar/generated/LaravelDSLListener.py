# Generated from LaravelDSL.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .LaravelDSLParser import LaravelDSLParser
else:
    from LaravelDSLParser import LaravelDSLParser

# This class defines a complete listener for a parse tree produced by LaravelDSLParser.
class LaravelDSLListener(ParseTreeListener):

    # Enter a parse tree produced by LaravelDSLParser#start_rule.
    def enterStart_rule(self, ctx:LaravelDSLParser.Start_ruleContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#start_rule.
    def exitStart_rule(self, ctx:LaravelDSLParser.Start_ruleContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#resource_block.
    def enterResource_block(self, ctx:LaravelDSLParser.Resource_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#resource_block.
    def exitResource_block(self, ctx:LaravelDSLParser.Resource_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#resource_body.
    def enterResource_body(self, ctx:LaravelDSLParser.Resource_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#resource_body.
    def exitResource_body(self, ctx:LaravelDSLParser.Resource_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#model_block.
    def enterModel_block(self, ctx:LaravelDSLParser.Model_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#model_block.
    def exitModel_block(self, ctx:LaravelDSLParser.Model_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#model_body.
    def enterModel_body(self, ctx:LaravelDSLParser.Model_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#model_body.
    def exitModel_body(self, ctx:LaravelDSLParser.Model_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#relation_def.
    def enterRelation_def(self, ctx:LaravelDSLParser.Relation_defContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#relation_def.
    def exitRelation_def(self, ctx:LaravelDSLParser.Relation_defContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#relation_type.
    def enterRelation_type(self, ctx:LaravelDSLParser.Relation_typeContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#relation_type.
    def exitRelation_type(self, ctx:LaravelDSLParser.Relation_typeContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#controller_block.
    def enterController_block(self, ctx:LaravelDSLParser.Controller_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#controller_block.
    def exitController_block(self, ctx:LaravelDSLParser.Controller_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#controller_body.
    def enterController_body(self, ctx:LaravelDSLParser.Controller_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#controller_body.
    def exitController_body(self, ctx:LaravelDSLParser.Controller_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#migration_block.
    def enterMigration_block(self, ctx:LaravelDSLParser.Migration_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#migration_block.
    def exitMigration_block(self, ctx:LaravelDSLParser.Migration_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#migration_body.
    def enterMigration_body(self, ctx:LaravelDSLParser.Migration_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#migration_body.
    def exitMigration_body(self, ctx:LaravelDSLParser.Migration_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#migration_field.
    def enterMigration_field(self, ctx:LaravelDSLParser.Migration_fieldContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#migration_field.
    def exitMigration_field(self, ctx:LaravelDSLParser.Migration_fieldContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#field_options.
    def enterField_options(self, ctx:LaravelDSLParser.Field_optionsContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#field_options.
    def exitField_options(self, ctx:LaravelDSLParser.Field_optionsContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#option_item.
    def enterOption_item(self, ctx:LaravelDSLParser.Option_itemContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#option_item.
    def exitOption_item(self, ctx:LaravelDSLParser.Option_itemContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#request_block.
    def enterRequest_block(self, ctx:LaravelDSLParser.Request_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#request_block.
    def exitRequest_block(self, ctx:LaravelDSLParser.Request_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#request_body.
    def enterRequest_body(self, ctx:LaravelDSLParser.Request_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#request_body.
    def exitRequest_body(self, ctx:LaravelDSLParser.Request_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#route_block.
    def enterRoute_block(self, ctx:LaravelDSLParser.Route_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#route_block.
    def exitRoute_block(self, ctx:LaravelDSLParser.Route_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#route_body.
    def enterRoute_body(self, ctx:LaravelDSLParser.Route_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#route_body.
    def exitRoute_body(self, ctx:LaravelDSLParser.Route_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#factory_block.
    def enterFactory_block(self, ctx:LaravelDSLParser.Factory_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#factory_block.
    def exitFactory_block(self, ctx:LaravelDSLParser.Factory_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#factory_body.
    def enterFactory_body(self, ctx:LaravelDSLParser.Factory_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#factory_body.
    def exitFactory_body(self, ctx:LaravelDSLParser.Factory_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#seeder_block.
    def enterSeeder_block(self, ctx:LaravelDSLParser.Seeder_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#seeder_block.
    def exitSeeder_block(self, ctx:LaravelDSLParser.Seeder_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#seeder_body.
    def enterSeeder_body(self, ctx:LaravelDSLParser.Seeder_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#seeder_body.
    def exitSeeder_body(self, ctx:LaravelDSLParser.Seeder_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#service_block.
    def enterService_block(self, ctx:LaravelDSLParser.Service_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#service_block.
    def exitService_block(self, ctx:LaravelDSLParser.Service_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#service_body.
    def enterService_body(self, ctx:LaravelDSLParser.Service_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#service_body.
    def exitService_body(self, ctx:LaravelDSLParser.Service_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#view_block.
    def enterView_block(self, ctx:LaravelDSLParser.View_blockContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#view_block.
    def exitView_block(self, ctx:LaravelDSLParser.View_blockContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#view_body.
    def enterView_body(self, ctx:LaravelDSLParser.View_bodyContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#view_body.
    def exitView_body(self, ctx:LaravelDSLParser.View_bodyContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#list_value.
    def enterList_value(self, ctx:LaravelDSLParser.List_valueContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#list_value.
    def exitList_value(self, ctx:LaravelDSLParser.List_valueContext):
        pass


    # Enter a parse tree produced by LaravelDSLParser#value.
    def enterValue(self, ctx:LaravelDSLParser.ValueContext):
        pass

    # Exit a parse tree produced by LaravelDSLParser#value.
    def exitValue(self, ctx:LaravelDSLParser.ValueContext):
        pass



del LaravelDSLParser