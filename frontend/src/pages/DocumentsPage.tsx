import { useEffect } from "react";
import { useState } from "react";
import { Link } from "react-router-dom";

import api from "../services/api";

export default function DocumentsPage() {

  const [documents, setDocuments] =
    useState<any[]>([]);

  useEffect(() => {

    api
      .get("/documents")
      .then((res) =>
        setDocuments(res.data)
      );

  }, []);

  return (
    <div>

      <h1>Documents</h1>

      {documents.map((doc) => (

        <div key={doc.id}>

          <Link
            to={`/documents/${doc.id}`}
          >
            {doc.file_name}
          </Link>

        </div>

      ))}

    </div>
  );
}