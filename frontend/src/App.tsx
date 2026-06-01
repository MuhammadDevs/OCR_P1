import {
  BrowserRouter,
  Routes,
  Route
}
from "react-router-dom";

import UploadPage from "./pages/UploadPage";
import DocumentsPage from "./pages/DocumentsPage";
import DocumentDetailPage from "./pages/DocumentDetailPage";

function App() {

  return (
    <BrowserRouter>

      <Routes>

        <Route
          path="/"
          element={<UploadPage />}
        />

        <Route
          path="/documents"
          element={<DocumentsPage />}
        />

        <Route
          path="/documents/:id"
          element={<DocumentDetailPage />}
        />

      </Routes>

    </BrowserRouter>
  );
}

export default App;