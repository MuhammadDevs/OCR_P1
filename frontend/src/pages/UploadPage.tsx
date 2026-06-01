import { useState } from "react";
import api from "../services/api";

export default function UploadPage() {

  const [file, setFile] = useState(null);

  const [extractedText, setExtractedText] =
    useState("");

  const upload = async () => {

    if (!file) {
      alert("Please select a PDF file");
      return;
    }

    try {

      const formData = new FormData();

      formData.append(
        "file",
        file
      );

      const response = await api.post(
        "/upload",
        formData
      );

      console.log(response.data);

      setExtractedText(
        response.data.extracted_text
      );

      alert("Uploaded Successfully");

    } catch (error) {

      console.error(error);

      alert("Upload Failed");

    }
  };

  return (
    <div
      style={{
        padding: "20px",
        fontFamily: "Arial"
      }}
    >

      <h1>Upload PDF</h1>

      <input
        type="file"
        accept=".pdf"
        onChange={(e) =>
          setFile(
            e.target.files[0]
          )
        }
      />

      <br />
      <br />

      <button onClick={upload}>
        Upload
      </button>

      {extractedText && (

        <div
          style={{
            marginTop: "30px"
          }}
        >

          <h2>Extracted Text</h2>

          <textarea
            value={extractedText}
            readOnly
            rows={20}
            style={{
              width: "100%",
              padding: "10px"
            }}
          />

        </div>

      )}

    </div>
  );
}