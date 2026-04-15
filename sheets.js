const { google } = require("googleapis");

const auth = new google.auth.GoogleAuth({
  credentials: require("./credentials.json"),
  scopes: ["https://www.googleapis.com/auth/spreadsheets"],
});

async function enviarParaSheets(dados) {
  const client = await auth.getClient();
  const sheets = google.sheets({ version: "v4", auth: client });

  await sheets.spreadsheets.values.append({
    spreadsheetId: "COLE_AQUI_O_ID_DA_PLANILHA",
    range: "Sheet1!A:F",
    valueInputOption: "USER_ENTERED",
    requestBody: {
      values: [dados],
    },
  });
}

module.exports = enviarParaSheets;