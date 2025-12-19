<div style="text-align: center; font-family: sans-serif;">
    <h1>Product Index</h1>

    <a href="{{ route('products.create') }}" style="display: inline-block; padding: 10px; background-color: #eee; text-decoration: none; border: 1px solid #ccc; margin-bottom: 20px;">+ Create New Product</a>

    <table border="1" cellpadding="10" cellspacing="0" align="center" style="width: 80%; margin: auto;">
        <thead>
            <tr style="background-color: #f2f2f2;">
                <th>Id</th>
                    <th>Name</th>
                    <th>Slug</th>
                    <th>Price</th>
                    <th>Description</th>
                    <th>Is_active</th>
                    <th>User_id</th>
                <th>Actions</th>
            </tr>
        </thead>
        <tbody>
            @foreach($products as $product)
                <tr>
                    <td>{{ $product->id }}</td>
                    <td>{{ $product->name }}</td>
                    <td>{{ $product->slug }}</td>
                    <td>{{ $product->price }}</td>
                    <td>{{ $product->description }}</td>
                    <td>{{ $product->is_active }}</td>
                    <td>{{ $product->user_id }}</td>
                    <td style="text-align: center;">
                        <a href="{{ route('products.show', $product) }}">Show</a> |
                        <a href="{{ route('products.edit', $product) }}">Edit</a> |
                        
                        <form action="{{ route('products.destroy', $product) }}" method="POST" style="display:inline;" onsubmit="return confirm('Are you sure?');">
                            @csrf
                            @method('DELETE')
                            <button type="submit" style="cursor: pointer; color: red; border: none; background: none; text-decoration: underline;">Delete</button>
                        </form>
                    </td>
                </tr>
            @endforeach
        </tbody>
    </table>
</div>
