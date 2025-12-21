export default async function generateTestDataService(datasetType, count) {
  const response = await fetch(`${process.env.REACT_APP_API_URL}/generate`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ dataset_type: datasetType, count }),
  });

  let data = await response.json();

  return data;
}
