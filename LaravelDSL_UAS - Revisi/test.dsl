resource "Product" {

    model {
        fillable: ["name","slug","price","description","is_active"]
        relations {
            belongsTo: "User"
            hasMany: "OrderItem"
        }
    }

    controller {
        methods: [index,show,create,store,edit,update,destroy]
    }

    request {
        name: ["required","string"]
        price: ["required","numeric"]
        is_active: ["boolean"]
    }

    migration {
        fields {
            id: "id"
            string: "name"
            string: "slug" (unique)
            decimal: "price" (10,2)
            text: "description" (nullable)
            boolean: "is_active" (default=true)
            foreignId: "user_id"
        }
    }

    route {
        resource: true
        web: true
    }

    view {
        enable: true
    }
}

resource "Customer" {

    model {
        fillable: ["name", "email"]
    }

    controller {
        methods: [index,show,create,store,edit,update,destroy]
    }

    request {
        name: ["required","string"]
        email: ["required","string"]
    }

    migration {
        fields {
            id: "id"
            string: "name"
            string: "email" (unique)
        }
    }

    route {
        resource: true
        web: true
    }

    view {
        enable: true
    }
}