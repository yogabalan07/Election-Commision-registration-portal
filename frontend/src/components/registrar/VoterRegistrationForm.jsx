import React, { useState } from "react";
import FaceCapture from "./FaceCapture.jsx";
import { createVoter } from "../../services/voterService";

const empty = {
  full_name: "", aadhaar: "", phone: "", email: "", age: "",
  gender: "Male", address: "", constituency: "", booth_number: "", face_image: "",
};

export default function VoterRegistrationForm() {
  const [form, setForm] = useState(empty);
  const [msg, setMsg] = useState("");

  const update = (k, v) => setForm({ ...form, [k]: v });

  const submit = async (e) => {
    e.preventDefault();
    try {
      await createVoter(form);
      setMsg("Voter submitted for approval.");
      setForm(empty);
    } catch (ex) {
      setMsg(ex.response?.data?.error || "Failed to register voter");
    }
  };

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Voter Registration</h2>
      {msg && <div className="mb-3 text-blue-700">{msg}</div>}
      <form onSubmit={submit} className="grid grid-cols-2 gap-4">
        <div className="space-y-3 bg-white p-4 rounded shadow">
          {[
            ["full_name", "Full Name"], ["aadhaar", "Aadhaar (12 digits)"],
            ["phone", "Phone"], ["email", "Email"],
            ["age", "Age"], ["address", "Address"],
            ["constituency", "Constituency"], ["booth_number", "Booth Number"],
          ].map(([k, l]) => (
            <input key={k} className="w-full border p-2 rounded" placeholder={l}
                   value={form[k]} onChange={e => update(k, e.target.value)} />
          ))}
          <select className="w-full border p-2 rounded" value={form.gender}
                  onChange={e => update("gender", e.target.value)}>
            <option>Male</option><option>Female</option><option>Other</option>
          </select>
          <button className="bg-blue-700 text-white px-4 py-2 rounded">Submit</button>
        </div>
        <div>
          <FaceCapture onCapture={(d) => update("face_image", d)} />
          {form.face_image && <img src={form.face_image} alt="capture" className="mt-2 max-w-sm rounded" />}
        </div>
      </form>
    </div>
  );
}
