import { useEffect, useState } from "react";
import {
  fetchUsers,
  createUser,
  updateUser,
  deleteUser,
} from "./api/userApi";

function App() {
  const [users, setUsers] = useState([]);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");

  const [editingId, setEditingId] = useState(null);
  const [editName, setEditName] = useState("");

  // Load users from backend
  const loadUsers = async () => {
    const data = await fetchUsers();
    setUsers(data);
  };

  useEffect(() => {
  const fetchData = async () => {
    await loadUsers();
  };

  fetchData();
}, []);

  // Create user
  const handleCreate = async () => {
    if (!name || !email) return alert("Name & Email required");
    await createUser({ name, email });
    setName("");
    setEmail("");
    loadUsers();
  };

  // Delete (soft delete)
  const handleDelete = async (id) => {
    await deleteUser(id);
    loadUsers();
  };

  // Update user
  const handleUpdate = async (id) => {
    await updateUser(id, { name: editName });
    setEditingId(null);
    setEditName("");
    loadUsers();
  };

  return (
    <div style={{ padding: "20px", maxWidth: "600px", margin: "auto" }}>
      <h1>User Management System</h1>

      {/* CREATE USER */}
      <h3>Add User</h3>
      <input
        placeholder="Name"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />
      <br />
      <input
        placeholder="Email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
      />
      <br />
      <button onClick={handleCreate}>Add</button>

      <hr />

      {/* USER LIST */}
      <h3>Users</h3>
      <ul>
        {users
          .filter((u) => !u.is_deleted) // 🔥 hide soft-deleted users
          .map((u) => (
            <li key={u.id} style={{ marginBottom: "10px" }}>
              {editingId === u.id ? (
                <>
                  <input
                    value={editName}
                    onChange={(e) => setEditName(e.target.value)}
                  />
                  <button onClick={() => handleUpdate(u.id)}>Save</button>
                  <button onClick={() => setEditingId(null)}>Cancel</button>
                </>
              ) : (
                <>
                  <strong>{u.name}</strong> — {u.email}
                  <button
                    style={{ marginLeft: "10px" }}
                    onClick={() => {
                      setEditingId(u.id);
                      setEditName(u.name);
                    }}
                  >
                    Edit
                  </button>
                  <button
                    style={{ marginLeft: "5px" }}
                    onClick={() => handleDelete(u.id)}
                  >
                    Delete
                  </button>
                </>
              )}
            </li>
          ))}
      </ul>
    </div>
  );
}

export default App;
