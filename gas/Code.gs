/**
 * 好きなもの手帖 保存用 Apps Script
 * スプレッドシートの「拡張機能 > Apps Script」に貼り付け、ウェブアプリとして公開して使う。
 * シート「回答」「メンバー」「追加されたお題」は初回アクセス時に自動で作られる。
 */
const COLS = {
  answers: ["名前", "お題ID", "お題", "1位", "2位", "3位", "更新日時"],
  people: ["名前", "鍵（ハッシュ）", "登録日時"],
  themes: ["お題ID", "お題", "追加した人", "追加日時", "カテゴリ"]
};
const SHEET_NAMES = { answers: "回答", people: "メンバー", themes: "追加されたお題" };
const KINDS = ["旅", "食", "カルチャー", "お店・場所", "くらし・自然"];
const LIMITS = { people: 300, answers: 5000, themes: 100 };

function sheet_(k) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let s = ss.getSheetByName(SHEET_NAMES[k]);
  if (!s) {
    s = ss.insertSheet(SHEET_NAMES[k]);
    s.appendRow(COLS[k]);
    s.setFrozenRows(1);
    s.getRange(1, 1, 1, COLS[k].length).setFontWeight("bold");
  }
  if (s.getRange(1, COLS[k].length).getValue() === "") s.getRange(1, 1, 1, COLS[k].length).setValues([COLS[k]]);
  return s;
}
function rows_(k) {
  const s = sheet_(k), n = s.getLastRow();
  return n < 2 ? [] : s.getRange(2, 1, n - 1, COLS[k].length).getValues();
}
function out_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
function hash_(x) {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, String(x))
    .map(b => ((b + 256) % 256).toString(16).padStart(2, "0")).join("");
}
function clean_(v, n) {
  return String(v == null ? "" : v).replace(/[\u0000-\u001f]/g, " ").trim().slice(0, n);
}
// 数式として解釈されないようにする
function safe_(v) { return /^[=+\-@]/.test(v) ? "'" + v : v; }
function time_(v) { return v instanceof Date ? v.getTime() : Number(v) || 0; }

function list_() {
  const answers = rows_("answers").map(r => ({
    name: String(r[0]), theme: String(r[1]), i: [r[3], r[4], r[5]].map(String), at: time_(r[6])
  }));
  const themes = rows_("themes").map(r => ({ id: String(r[0]), t: String(r[1]), by: String(r[2]), at: time_(r[3]), cat: String(r[4] || "") }));
  return { ok: true, answers: answers, themes: themes };
}

function doGet() { return out_(list_()); }

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const b = JSON.parse((e && e.postData && e.postData.contents) || "{}");
    const name = clean_(b.name, 20), key = String(b.key || "");
    if (!name || key.length < 16) return out_({ ok: false, error: "名前か鍵がありません" });
    const auth = checkUser_(name, key);
    if (!auth.ok) return out_(auth);
    if (b.action === "hello") return out_({ ok: true });
    if (b.action === "save") return out_(save_(name, b));
    if (b.action === "addTheme") return out_(addTheme_(name, b));
    if (b.action === "deleteTheme") return out_(deleteTheme_(name, b));
    return out_({ ok: false, error: "不明な操作です" });
  } catch (err) {
    return out_({ ok: false, error: "サーバーでエラーが起きました" });
  } finally {
    lock.releaseLock();
  }
}

// 名前ごとに最初の端末の鍵を覚え、ほかの鍵からの書き込みを断る
function checkUser_(name, key) {
  const rs = rows_("people"), h = hash_(key);
  const i = rs.findIndex(r => String(r[0]) === name);
  if (i < 0) {
    if (rs.length >= LIMITS.people) return { ok: false, error: "登録人数の上限に達しました" };
    sheet_("people").appendRow([safe_(name), h, new Date()]);
    return { ok: true };
  }
  return String(rs[i][1]) === h ? { ok: true } : { ok: false, code: "taken", error: "この名前は別の端末で使われています" };
}

function save_(name, b) {
  const theme = clean_(b.theme, 40), title = clean_(b.title, 30);
  if (!/^[bc][a-z0-9]+$/.test(theme)) return { ok: false, error: "お題が正しくありません" };
  const items = [0, 1, 2].map(k => clean_((b.items || [])[k], 40));
  const has = items.some(x => x);
  const s = sheet_("answers"), rs = rows_("answers");
  const i = rs.findIndex(r => String(r[0]) === name && String(r[1]) === theme);
  const row = [safe_(name), theme, safe_(title)].concat(items.map(safe_), [new Date()]);
  if (i >= 0) {
    if (has) s.getRange(i + 2, 1, 1, row.length).setValues([row]);
    else s.deleteRow(i + 2);
  } else if (has) {
    if (rs.length >= LIMITS.answers) return { ok: false, error: "回答数の上限に達しました" };
    s.appendRow(row);
  }
  return list_();
}

function addTheme_(name, b) {
  const t = clean_(b.t, 30);
  if (!t) return { ok: false, error: "お題を入力してください" };
  const rs = rows_("themes");
  if (rs.some(r => String(r[1]) === t)) return { ok: false, error: "同じお題がすでにあります" };
  if (rs.length >= LIMITS.themes) return { ok: false, error: "お題の数の上限に達しました" };
  const id = "c" + Date.now().toString(36) + Math.floor(Math.random() * 1e6).toString(36);
  const cat = KINDS.indexOf(String(b.cat)) >= 0 ? String(b.cat) : "";
  sheet_("themes").appendRow([id, safe_(t), safe_(name), new Date(), cat]);
  const res = list_();
  res.id = id;
  return res;
}

function deleteTheme_(name, b) {
  const id = clean_(b.id, 40), rs = rows_("themes");
  const i = rs.findIndex(r => String(r[0]) === id);
  if (i < 0) return list_();
  if (String(rs[i][2]) !== name) return { ok: false, error: "お題を追加した本人だけが削除できます" };
  sheet_("themes").deleteRow(i + 2);
  return list_();
}
