<div style="font-family: sans-serif; padding: 20px;">
    <h1>Edit Product</h1>
    <a href="{{ route('products.index') }}">Back to List</a>
    <hr>

    <form method="POST" action="{{ route('products.update', $product ) }}">
        @csrf
        @method('PUT')
            <div style="margin-bottom: 10px;"><label>Name:</label><br><input type="text" name="name" value="{{ $product->name }}" required></div>
    <div style="margin-bottom: 10px;"><label>Slug:</label><br><input type="text" name="slug" value="{{ $product->slug }}" required></div>
    <div style="margin-bottom: 10px;"><label>Price:</label><br><input type="number" name="price" value="{{ $product->price }}" required></div>
    <div style="margin-bottom: 10px;"><label>Description:</label><br><input type="text" name="description" value="{{ $product->description }}" required></div>
    <div style="margin-bottom: 10px;"><label>Is_active:</label><br><input type="text" name="is_active" value="{{ $product->is_active }}" required></div>
        <br>
        <button type="submit" style="padding: 10px 20px;">Update</button>
    </form>
</div>
