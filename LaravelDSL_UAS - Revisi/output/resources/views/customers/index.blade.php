<div style="text-align: center; font-family: sans-serif;">
    <h1>Customer Index</h1>

    <a href="{{ route('customers.create') }}" style="display: inline-block; padding: 10px; background-color: #eee; text-decoration: none; border: 1px solid #ccc; margin-bottom: 20px;">+ Create New Customer</a>

    <table border="1" cellpadding="10" cellspacing="0" align="center" style="width: 80%; margin: auto;">
        <thead>
            <tr style="background-color: #f2f2f2;">
                <th>Id</th>
                    <th>Name</th>
                    <th>Email</th>
                <th>Actions</th>
            </tr>
        </thead>
        <tbody>
            @foreach($customers as $customer)
                <tr>
                    <td>{{ $customer->id }}</td>
                    <td>{{ $customer->name }}</td>
                    <td>{{ $customer->email }}</td>
                    <td style="text-align: center;">
                        <a href="{{ route('customers.show', $customer) }}">Show</a> |
                        <a href="{{ route('customers.edit', $customer) }}">Edit</a> |
                        
                        <form action="{{ route('customers.destroy', $customer) }}" method="POST" style="display:inline;" onsubmit="return confirm('Are you sure?');">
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
