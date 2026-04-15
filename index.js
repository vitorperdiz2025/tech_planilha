const express = require("express");
const cors = require("cors");
const enviarParaSheets = require("./sheets");

const app = express();

app.use(cors());
app.use(express.json());

app.post("/", async (req, res) => {
  try {
    const { despesa, requisitos } = req.body;

    for (const r of requisitos) {
      await enviarParaSheets([
        despesa,
        r.nome,
        r.documento,
        r.icm.join(","),
        r.iav.join(","),
        "OK"
      ]);
    }

    res.send("salvo");
  } catch (err) {
    console.error(err);
    res.status(500).send("erro");
  }
});

app.listen(3000, () => console.log("rodando na 3000"));