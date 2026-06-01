import { useEffect } from "react";
import { useParams } from "react-router-dom";
import { useState } from "react";

import api from "../services/api";

export default function DocumentDetailPage() {

  const { id } = useParams();

  const [document, setDocument] =
    useState<any>();

  useEffect(() => {

    api
      .get(`/documents/${id}`)
      .then((res) =>
        setDocument(res.data)
      );

  }, [id]);

  if (!document)
    return <div>Loading...</div>;

  return (
    <div>

      <h1>
        {document.file_name}
      </h1>

      <pre>
        {document.extracted_text}
      </pre>

    </div>
  );
}