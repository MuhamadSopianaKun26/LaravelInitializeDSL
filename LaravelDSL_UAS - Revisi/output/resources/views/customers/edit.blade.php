<div style="font-family: sans-serif; padding: 20px;">
    <h1>Edit Customer</h1>
    <a href="{{ route('customers.index') }}">Back to List</a>
    <hr>

    <form method="POST" action="{{ route('customers.update', $customer ) }}">
        @csrf
        @method('PUT')
            <div style="margin-bottom: 10px;"><label>Name:</label><br><input type="text" name="name" value="{{ $customer->name }}" required></div>
    <div style="margin-bottom: 10px;"><label>Email:</label><br><input type="email" name="email" value="{{ $customer->email }}" required></div>
        <br>
        <button type="submit" style="padding: 10px 20px;">Update</button>
    </form>
</div>
