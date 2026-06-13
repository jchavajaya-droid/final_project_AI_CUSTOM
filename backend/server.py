import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from backend.assistant import answer_question
from backend.context_store import ContextStore
from backend.cag import apply_context

context_store = ContextStore()


class ExamRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/health":
            self._send_json(200, {"status": "ok"})
            return

        if parsed.path == "/api/context":
            query = parse_qs(parsed.query)
            user_id = query.get("user_id", [""])[0]
            if not user_id:
                self._send_json(400, {"error": "user_id is required"})
                return

            try:
                items = context_store.list_for_user(user_id)
            except NotImplementedError as error:
                self._send_json(501, {"error": str(error)})
                return

            self._send_json(200, {"user_id": user_id, "context": items})
            return

        self._send_json(404, {"error": "not found"})

    def do_POST(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/ask":
            payload = self._read_json()
            user_id = payload.get("user_id")
            question = payload.get("question")

            if not user_id or not question:
                self._send_json(400, {"error": "user_id and question are required"})
                return

            # 1. Traemos la respuesta completa generada por el asistente nativo
            base_response_dict = answer_question(user_id, question)
            base_answer = base_response_dict.get("answer", "")
            sources = base_response_dict.get("sources", [])

            # 2. Obtenemos el contexto actual del usuario
            context_list = context_store.list_for_user(user_id)
            
            # Reconvertimos temporalmente a diccionario plano para la función apply_context
            context_items_dict = {item["key"]: item["value"] for item in context_list}

            # 3. Aplicamos la lógica CAG para enriquecer el texto
            final_answer = apply_context(user_id, question, base_answer, context_items_dict)

            # 4. Extraemos las llaves del contexto que fueron utilizadas
            context_used_keys = list(context_items_dict.keys())

            # 5. Estructuramos la respuesta respetando estrictamente el contrato completo
            response_payload = {
                "question": question,
                "answer": final_answer,
                "sources": sources,               # Conserva las fuentes del RAG base
                "context_used": context_used_keys  # Proporciona las llaves de contexto usadas
            }

            self._send_json(200, response_payload)
            return

        if parsed.path == "/api/context":
            payload = self._read_json()
            user_id = payload.get("user_id")
            key = payload.get("key")
            value = payload.get("value")

            if not user_id or not key or value is None:
                self._send_json(400, {"error": "user_id, key and value are required"})
                return

            try:
                context_store.save(user_id, key, value)
            except NotImplementedError as error:
                self._send_json(501, {"error": str(error)})
                return

            # Contrato estricto: la prueba busca assertTrue(body["saved"])
            self._send_json(201, {"saved": True})
            return

        self._send_json(404, {"error": "not found"})

    def _read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        if length == 0:
            return {}
        raw_body = self.rfile.read(length).decode("utf-8")
        return json.loads(raw_body)

    def _send_json(self, status_code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send_json(200, {"status": "ok"})

    def log_message(self, format, *args):
        return


def create_server(host="127.0.0.1", port=8000):
    return ThreadingHTTPServer((host, port), ExamRequestHandler)


if __name__ == "__main__":
    server = create_server()
    print("Backend running at http://127.0.0.1:8000")
    server.serve_forever()