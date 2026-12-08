import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000/api/ordenes/";

export default function App() {
  const [ordenes, setOrdenes] = useState([]);
  const [mensaje, setMensaje] = useState("");

 async function cargarOrdenes() {
    try {
      const respuesta = await fetch(API);
      setOrdenes(await respuesta.json());
    } catch {
      setMensaje("Error: no se pudo cargar la lista. Revisa el servidor.");
    }
  }

  useEffect(() => {
    cargarOrdenes();
  }, []);
 


 async function enviar(url, datos, textoExito) {
    let respuesta, resultado;
    try {
      respuesta = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(datos),
      });
      resultado = await respuesta.json();
    } catch {
      setMensaje("Error: no hubo respuesta. Revisa el historial antes de reintentar.");
      return false;
    }

    if (!respuesta.ok) {
      setMensaje("Error: " + Object.values(resultado).flat().join(" "));
      return false;
    }
    setMensaje(textoExito);
    await cargarOrdenes();
    return true;
  }

  async function crearOrden(e) {
    e.preventDefault();
    const form = e.target;
    const datos = Object.fromEntries(new FormData(form));
    if (await enviar(API, datos, "Orden creada.")) form.reset();
  }

  return (
    <main>
      <h1>Órdenes de producción</h1>
      {mensaje && <p className="mensaje">{mensaje}</p>}

      <form onSubmit={crearOrden}>
        <input name="folio" placeholder="Folio" required />
        <input name="producto" placeholder="Producto" required />
        <input name="cantidad_planeada" type="number" min="1" placeholder="Cantidad" required />
        <button>Crear orden</button>
      </form>

      {ordenes.map((orden) => (
        <Orden key={orden.id} orden={orden} enviar={enviar} />
      ))}
    </main>
  );
}

function Orden({ orden, enviar }) {
  const [cantidad, setCantidad] = useState("");
  const [historial, setHistorial] = useState(null);
  const url = API + orden.id + "/avances/";
  const porcentaje = Math.floor((orden.cantidad_producida * 100) / orden.cantidad_planeada);

  async function verHistorial() {
    const respuesta = await fetch(url);
    setHistorial(await respuesta.json());
  }

  async function registrar(e) {
    e.preventDefault();
    const ok = await enviar(url, { cantidad: Number(cantidad) }, "Avance registrado.");
    if (ok) {
      setCantidad("");
      if (historial) verHistorial();
    }
  }

  return (
    <section>
      <h3>{orden.folio} - {orden.producto}</h3>
      <p>
        Estado: {orden.estado.replace("_", " ")} | {orden.cantidad_producida} de{" "}
        {orden.cantidad_planeada} ({porcentaje}%)
      </p>
      <progress value={porcentaje} max="100" />

      {orden.estado !== "completada" && (
        <form onSubmit={registrar}>
          <input type="number" min="1" placeholder="Unidades" required
            value={cantidad} onChange={(e) => setCantidad(e.target.value)} />
          <button>Registrar avance</button>
        </form>
      )}

      <button onClick={verHistorial}>Ver historial</button>
      {historial && historial.length === 0 && <p>Sin avances.</p>}
      <ul>
        {historial?.map((a) => (
          <li key={a.id}>
            {a.cantidad} unidades - {new Date(a.fecha_registro).toLocaleString()}
          </li>
        ))}
      </ul>
    </section>
  );
}