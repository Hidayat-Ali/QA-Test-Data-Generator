import "bootstrap/dist/css/bootstrap.min.css";
import "./App.css";
import { useState } from "react";
import generateTestDataService from "./services/apiService";

function App() {
  const [data, setData] = useState(null);
  const [datasetType, setDatasetType] = useState("user");
  const [count, setCount] = useState(1);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const generateData = async (datasetType, count) => {
    setLoading(true);
    setError(null);

    try {
      const response = await generateTestDataService(datasetType, count);

      console.log("API response:", response);

      setData(response);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <div className="container">
        <div>
          <h1 className="text-center text-secondary">QA Test Data Generator</h1>
          <div className="container-fluid  p-3 ">
            <div
              className="row align-items-center"
              style={{ minHeight: "120px" }}
            >
              <div className="col-6">
                <button className="btn btn-success m-2">Export CSV</button>
              </div>
              <div className="col d-flex gap-3">
                <div className="col">
                  <label className="form-label">Count</label>
                  <input
                    type="number"
                    className="form-control"
                    placeholder="Enter number of users"
                    max={100}
                    min={0}
                    value={count}
                    onChange={(e) => setCount(Number(e.target.value))}
                  />
                </div>
                <div className="col">
                  <label className="form-label"> dataset type</label>
                  <select
                    className="form-select"
                    value={datasetType}
                    onChange={(e) => setDatasetType(e.target.value)}
                  >
                    <option value="user">Users</option>
                    <option value="order">Orders</option>
                  </select>
                </div>
                <div className="col d-flex align-items-end">
                  <button
                    className="btn btn-primary "
                    onClick={() => generateData(datasetType, count)}
                  >
                    Generate Data
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
        {loading ? (
          <p className="h1 text-center text-success">
            Loading
            <span className="dot">.</span>
            <span className="dot">.</span>
            <span className="dot">.</span>
          </p>
        ) : (
          <table border="1" className="table table-striped">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Age</th>
              </tr>
            </thead>

            <tbody>
              {data &&
                data.dataset_type === "user" &&
                data.data.map((item) => (
                  <tr key={item.id}>
                    <td>{item.id}</td>
                    <td>{item.name}</td>
                    <td>{item.email}</td>
                  </tr>
                ))}

              {data &&
                data.dataset_type === "order" &&
                data.data.map((item) => (
                  <tr key={item.id}>
                    <td>{item.id}</td>
                    <td>{item.user_id}</td>
                    <td>{item.amount}</td>
                  </tr>
                ))}
            </tbody>
          </table>
        )}
      </div>
    </>
  );
}

export default App;
