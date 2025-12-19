from grammar.generated.LaravelDSLParser import LaravelDSLParser
from grammar.generated.LaravelDSLVisitor import LaravelDSLVisitor

class ASTVisitor(LaravelDSLVisitor):

    # entry
    def visitResource_block(self, ctx:LaravelDSLParser.Resource_blockContext):
        name = ctx.STRING().getText().strip('"')

        # initialize result resource obj
        result = {
            "type": "resource",
            "name": name
        }

        # visit each body inside resource
        for body in ctx.resource_body():
            item = self.visit(body)
            if item:
                # merge keys
                result.update(item)

        return result

    # =============================
    # MODEL
    # =============================
    def visitModel_block(self, ctx:LaravelDSLParser.Model_blockContext):
        model = {
            "model": {
                "fillable": [],
                "relations": []
            }
        }

        for body in ctx.model_body():
            m = self.visit(body)
            if m is None:
                continue

            # fillable
            if "fillable" in m:
                model["model"]["fillable"] = m["fillable"]

            # relations
            if "relations" in m:
                model["model"]["relations"] = m["relations"]

        return model

    def visitModel_body(self, ctx:LaravelDSLParser.Model_bodyContext):
        # fillable
        if ctx.FILLABLE():
            values = self.visit(ctx.list_value())
            return {"fillable": values}

        # relations
        if ctx.RELATIONS():
            rels = []
            for r in ctx.relation_def():
                rels.append(self.visit(r))
            return {"relations": rels}

    def visitRelation_def(self, ctx:LaravelDSLParser.Relation_defContext):
        rtype = ctx.relation_type().getText()
        target = ctx.STRING().getText().strip('"')
        return {"type": rtype, "target": target}

    # =============================
    # CONTROLLER
    # =============================
    def visitController_block(self, ctx:LaravelDSLParser.Controller_blockContext):
        methods = []
        for body in ctx.controller_body():
            if body.METHODS():
                methods = self.visit(body.list_value())
        return {"controller": {"methods": methods}}

    # =============================
    # REQUEST
    # =============================
    def visitRequest_block(self, ctx:LaravelDSLParser.Request_blockContext):
        rules = {}
        for body in ctx.request_body():
            field = body.IDENT().getText()
            values = self.visit(body.list_value())
            rules[field] = values
        return {"request": {"rules": rules}}

    # =============================
    # MIGRATION
    # =============================
    def visitMigration_block(self, ctx:LaravelDSLParser.Migration_blockContext):
        fields = []
        for body in ctx.migration_body():
            # only one: fields { ... }
            for f in body.migration_field():
                fields.append(self.visit(f))
        return {"migration": {"fields": fields}}

    def visitMigration_field(self, ctx:LaravelDSLParser.Migration_fieldContext):
        ftype = ctx.IDENT().getText()
        fname = ctx.STRING().getText().strip('"')

        options = []
        if ctx.field_options():
            options = self.visit(ctx.field_options())

        return {"type": ftype, "name": fname, "options": options}

    def visitField_options(self, ctx:LaravelDSLParser.Field_optionsContext):
        opts = []
        for item in ctx.option_item():
            opts.append(self.visit(item))
        return opts

    def visitOption_item(self, ctx:LaravelDSLParser.Option_itemContext):
        if ctx.STRING():
            return ctx.STRING().getText().strip('"')
        if ctx.NUMBER():
            return int(ctx.NUMBER().getText())
        if ctx.BOOL():
            return ctx.BOOL().getText() == "true"
        if ctx.UNIQUE():
            return "unique"
        if ctx.NULLABLE():
            return "nullable"
        if ctx.DEFAULT():
            # default = something
            val = ctx.getChild(2).getText()
            return f"default={val}"
        return None

    # =============================
    # ROUTE
    # =============================
    def visitRoute_block(self, ctx:LaravelDSLParser.Route_blockContext):
        route = {}
        for body in ctx.route_body():
            key = body.getChild(0).getText()
            val = body.getChild(2).getText()
            route[key] = (val == "true")
        return {"route": route}

    # =============================
    # FACTORY
    # =============================
    def visitFactory_block(self, ctx:LaravelDSLParser.Factory_blockContext):
        data = {}
        for body in ctx.factory_body():
            key = body.IDENT().getText()
            val = body.getChild(2).getText()
            data[key] = val.strip('"')
        return {"factory": data}

    # =============================
    # SEEDER
    # =============================
    def visitSeeder_block(self, ctx:LaravelDSLParser.Seeder_blockContext):
        data = {}
        for body in ctx.seeder_body():
            key = body.IDENT().getText()
            val = body.getChild(2).getText().strip('"')
            data[key] = val
        return {"seeder": data}

    # =============================
    # SERVICE
    # =============================
    def visitService_block(self, ctx:LaravelDSLParser.Service_blockContext):
        data = {}
        for body in ctx.service_body():
            key = body.IDENT().getText()
            val = body.STRING().getText().strip('"')
            data[key] = val
        return {"service": data}

    # =============================
    # VIEW
    # =============================
    def visitView_block(self, ctx:LaravelDSLParser.View_blockContext):
        data = {}
        for body in ctx.view_body():
            key = body.IDENT().getText()
            val = body.getChild(2).getText()
            data[key] = (val == "true")
        return {"view": data}

    # =============================
    # LIST / VALUE
    # =============================
    def visitList_value(self, ctx:LaravelDSLParser.List_valueContext):
        return [ self.visit(v) for v in ctx.value() ]

    def visitValue(self, ctx:LaravelDSLParser.ValueContext):
        if ctx.STRING():
            return ctx.STRING().getText().strip('"')
        if ctx.NUMBER():
            return int(ctx.NUMBER().getText())
        if ctx.BOOL():
            return ctx.BOOL().getText() == "true"
        if ctx.IDENT():
            return ctx.IDENT().getText()
        return None
