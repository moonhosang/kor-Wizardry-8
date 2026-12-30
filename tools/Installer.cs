// Wizardry 8 한국어 패치 설치기 (.NET Framework 4, 추가 설치 불필요)
// payload 에는 게임 원본과의 차이만 들어 있다. 원본은 사용자의 Data\\DATA.SLF 와 Wiz8.exe 에서 읽고, 해시가 맞을 때만 한국어 파일을 만든다.
// DATA.SLF 는 고치지 않는다. 게임은 Data 폴더에 낱개 파일이 있으면 그 파일을 먼저 읽는다.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Reflection;
using System.Security.Cryptography;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading.Tasks;
using System.Windows.Forms;
using Microsoft.Win32;
[assembly: AssemblyTitle("Wizardry 8 Korean Patch")]
[assembly: AssemblyVersion("1.0.0.0")]

class Patch
{
    const string UndoFile = "KoreanPatch_undo.bin";                // 설치 전 상태 기록. 복원할 때 필요
    const string Exe = "Wiz8.exe";
    readonly string game; readonly Action<string, int> log;
    class Item { public string Path; public byte[] Src, Dst, Delta; }
    public Patch(string g, Action<string, int> l) { game = g; log = l; }
    string At(string rel) { return Path.Combine(game, rel); }
    public static bool Valid(string g)
    {
        try { return !string.IsNullOrEmpty(g) && new[] { Exe, "Data\\DATA.SLF" }.All(f => File.Exists(Path.Combine(g, f))); }
        catch (ArgumentException) { return false; }
    }
    public static bool Running() { return Process.GetProcessesByName("Wiz8").Length > 0; }
    static byte[] Hash(byte[] b) { using (var s = SHA1.Create()) return s.ComputeHash(b); }

    static List<Item> Load()
    {
        var l = new List<Item>();
        using (var s = Assembly.GetExecutingAssembly().GetManifestResourceStream("payload"))
        using (var z = new DeflateStream(s, CompressionMode.Decompress))
        using (var r = new BinaryReader(z))
            for (int n = r.ReadInt32(); n > 0; n--)
                l.Add(new Item { Path = Encoding.UTF8.GetString(r.ReadBytes(r.ReadInt32())).Replace('/', '\\'), Src = r.ReadBytes(20), Dst = r.ReadBytes(20), Delta = r.ReadBytes(r.ReadInt32()) });
        return l;
    }
    // 차이 = (새 바이트 길이, 원본 위치, 복사 길이) 의 나열 + 새 바이트
    static byte[] Apply(byte[] a, byte[] d)
    {
        int n = BitConverter.ToInt32(d, 0), q = 4 + n * 12; var o = new MemoryStream();
        for (int i = 0; i < n; i++)
        {
            int p = 4 + i * 12, l = BitConverter.ToInt32(d, p); o.Write(d, q, l); q += l;
            o.Write(a, BitConverter.ToInt32(d, p + 4), BitConverter.ToInt32(d, p + 8));
        }
        return o.ToArray();
    }
    // DATA.SLF: 머리 532바이트(512에 파일 수), 끝에 280바이트짜리 목록(이름 256, 위치, 길이)
    Dictionary<string, byte[]> Archive(HashSet<string> want)
    {
        var o = new Dictionary<string, byte[]>(StringComparer.OrdinalIgnoreCase);
        using (var f = File.OpenRead(At("Data\\DATA.SLF")))
        using (var r = new BinaryReader(f))
        {
            f.Position = 512; int n = r.ReadInt32(); if (n <= 0 || n > 100000 || f.Length < 532 + n * 280L) return o;
            f.Position = f.Length - n * 280L; var t = r.ReadBytes(n * 280);
            for (int i = 0; i < n; i++)
            {
                int p = i * 280, e = p; while (e < p + 256 && t[e] != 0) e++;
                string k = Encoding.ASCII.GetString(t, p, e - p); if (!want.Contains(k)) continue;
                long pos = BitConverter.ToUInt32(t, p + 256), len = BitConverter.ToUInt32(t, p + 260); if (pos + len > f.Length) continue;
                f.Position = pos; o[k] = r.ReadBytes((int)len);
            }
        }
        return o;
    }
    static void Write(string p, byte[] b)
    {
        Directory.CreateDirectory(Path.GetDirectoryName(p)); string t = p + ".kotmp";
        File.WriteAllBytes(t, b); File.Copy(t, p, true); File.Delete(t);
    }

    // 설치 전 상태: 경로 -> 원래 내용(없던 파일은 null)
    Dictionary<string, byte[]> ReadUndo()
    {
        var o = new Dictionary<string, byte[]>(StringComparer.OrdinalIgnoreCase); if (!Installed) return o;
        using (var z = new DeflateStream(File.OpenRead(At(UndoFile)), CompressionMode.Decompress))
        using (var r = new BinaryReader(z))
            for (int n = r.ReadInt32(); n > 0; n--) { string k = Encoding.UTF8.GetString(r.ReadBytes(r.ReadInt32())); int l = r.ReadInt32(); o[k] = l < 0 ? null : r.ReadBytes(l); }
        return o;
    }
    void WriteUndo(Dictionary<string, byte[]> u)
    {
        var m = new MemoryStream();
        using (var z = new DeflateStream(m, CompressionMode.Compress, true))
        using (var w = new BinaryWriter(z))
        {
            w.Write(u.Count);
            foreach (var x in u) { var k = Encoding.UTF8.GetBytes(x.Key); w.Write(k.Length); w.Write(k); w.Write(x.Value == null ? -1 : x.Value.Length); if (x.Value != null) w.Write(x.Value); }
        }
        Write(At(UndoFile), m.ToArray());
    }
    public bool Installed { get { return File.Exists(At(UndoFile)); } }

    public void Install()
    {
        log("패치 데이터를 읽는 중...", 5); var items = Load(); var undo = ReadUndo();
        var src = Archive(new HashSet<string>(items.Where(i => i.Path != Exe).Select(i => i.Path.Substring(5)), StringComparer.OrdinalIgnoreCase));
        var made = new List<KeyValuePair<string, byte[]>>(); int c = 0;
        foreach (var i in items)
        {
            byte[] a = null, b;
            if (i.Path == Exe)
            {
                a = File.ReadAllBytes(At(Exe));
                if (!Hash(a).SequenceEqual(i.Src) && undo.TryGetValue(Exe, out b) && b != null) a = b; // 이미 패치한 exe 면 보관해 둔 원본을 씀
            }
            else src.TryGetValue(i.Path.Substring(5), out a);
            if (a == null || !Hash(a).SequenceEqual(i.Src)) throw new Exception("이 패치가 지원하는 게임 버전(Steam판 1.2.4)이 아닙니다: " + i.Path + "\nSteam에서 '게임 파일 무결성 검사'를 한 뒤 다시 시도하세요. 파일은 변경하지 않았습니다.");
            b = Apply(a, i.Delta); if (!Hash(b).SequenceEqual(i.Dst)) throw new Exception("패치 데이터가 손상되었습니다. 다시 내려받으세요. 파일은 변경하지 않았습니다.");
            if (i.Path == Exe && !undo.ContainsKey(Exe)) undo[Exe] = a;
            made.Add(new KeyValuePair<string, byte[]>(i.Path, b)); log("한국어 파일을 만드는 중... " + (++c) + "/" + items.Count, 10 + c * 50 / items.Count);
        }
        foreach (var x in made) if (!undo.ContainsKey(x.Key)) undo[x.Key] = File.Exists(At(x.Key)) ? File.ReadAllBytes(At(x.Key)) : null;
        WriteUndo(undo); c = 0;                                       // 파일을 바꾸기 전에 원래 상태부터 저장
        foreach (var x in made) { Write(At(x.Key), x.Value); log("파일을 설치하는 중... " + (++c) + "/" + made.Count, 60 + c * 40 / made.Count); }
        log("설치 완료", 100);
    }
    public void Restore()
    {
        if (!Installed) throw new Exception("패치가 설치되지 않은 상태라 복원할 것이 없습니다.");
        var u = ReadUndo(); int c = 0; string full = Path.GetFullPath(game).TrimEnd('\\') + "\\";
        foreach (var x in u)
        {
            string p = Path.GetFullPath(At(x.Key)); if (!p.StartsWith(full, StringComparison.OrdinalIgnoreCase)) continue;
            if (x.Value != null) Write(p, x.Value);
            else
            {
                if (File.Exists(p)) File.Delete(p);
                string d = Path.GetDirectoryName(p); // 패치 때문에 생긴 빈 폴더도 정리
                while (d.Length > full.Length && (!Directory.Exists(d) || !Directory.EnumerateFileSystemEntries(d).Any())) { if (Directory.Exists(d)) Directory.Delete(d); d = Path.GetDirectoryName(d); }
            }
            log("복원하는 중... " + (++c) + "/" + u.Count, c * 95 / u.Count);
        }
        File.Delete(At(UndoFile)); log("설치 전 상태로 복원했습니다", 100);
    }
}

class Win : Form
{
    const string Folder = "Wizardry8";
    readonly TextBox path = new TextBox(); readonly Label state = new Label(); readonly ProgressBar bar = new ProgressBar();
    readonly Button install = new Button(), restore = new Button(), browse = new Button();

    static string Find()
    {
        for (var d = new DirectoryInfo(AppDomain.CurrentDomain.BaseDirectory); d != null; d = d.Parent) if (Patch.Valid(d.FullName)) return d.FullName; // 게임 폴더 안에 압축을 푼 경우
        var steam = new List<string>();
        foreach (var k in new[] { new[] { @"HKEY_CURRENT_USER\Software\Valve\Steam", "SteamPath" }, new[] { @"HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath" } })
        { var v = Registry.GetValue(k[0], k[1], null) as string; if (v != null) steam.Add(v.Replace('/', '\\')); }
        foreach (var s in steam.ToArray())
        {
            string f = Path.Combine(s, "steamapps\\libraryfolders.vdf");
            if (File.Exists(f)) foreach (Match m in Regex.Matches(File.ReadAllText(f), "\"path\"\\s+\"([^\"]+)\"")) steam.Add(m.Groups[1].Value.Replace("\\\\", "\\"));
        }
        return steam.Select(s => Path.Combine(s, "steamapps\\common", Folder)).FirstOrDefault(Patch.Valid) ?? "";
    }
    void Check()
    {
        bool ok = Patch.Valid(path.Text.Trim());
        state.ForeColor = ok ? Color.FromArgb(20, 110, 60) : Color.FromArgb(180, 50, 20);
        state.Text = ok ? "게임을 찾았습니다. '한국어 패치 설치'를 누르세요." : "게임을 찾지 못했습니다. '찾기...'로 " + Folder + " 폴더를 지정하세요.";
    }
    public Win()
    {
        Text = "Wizardry 8 한국어 패치 1.0"; AutoScaleMode = AutoScaleMode.None; Font = new Font("맑은 고딕", 15f, FontStyle.Regular, GraphicsUnit.Pixel);
        ClientSize = new Size(660, 250); FormBorderStyle = FormBorderStyle.FixedDialog; MaximizeBox = false; StartPosition = FormStartPosition.CenterScreen;
        var a = new Label { Text = "게임 설치 폴더", Location = new Point(16, 14), AutoSize = true };
        path.SetBounds(16, 40, 540, 26); path.Text = Find(); browse.Text = "찾기..."; browse.SetBounds(564, 39, 80, 28);
        var b = new Label { Text = "설치한 뒤 게임을 실행하면 바로 한국어로 나옵니다.\n대화창과 수수께끼에 직접 입력하는 말은 영어로 써야 합니다.", Location = new Point(16, 76), Size = new Size(628, 48) };
        state.SetBounds(16, 128, 628, 24); bar.SetBounds(16, 156, 628, 18);
        install.Text = "한국어 패치 설치"; install.SetBounds(16, 192, 310, 42); restore.Text = "원본으로 복원"; restore.SetBounds(334, 192, 310, 42);
        Controls.AddRange(new Control[] { a, path, browse, b, state, bar, install, restore });
        path.TextChanged += (s, e) => Check(); Check();
        browse.Click += (s, e) => { using (var d = new FolderBrowserDialog { Description = Folder + " 폴더를 선택하세요" }) if (d.ShowDialog(this) == DialogResult.OK) path.Text = d.SelectedPath; };
        install.Click += (s, e) => Go(p => p.Install(), "설치가 끝났습니다.\n\nSteam에서 게임을 실행하면 한국어로 나옵니다.");
        restore.Click += (s, e) => Go(p => p.Restore(), "설치 전 상태로 복원했습니다.");
    }
    protected override void OnShown(EventArgs e) { base.OnShown(e); install.Select(); }
    async void Go(Action<Patch> job, string done)
    {
        string g = path.Text.Trim(), error = null;
        if (!Patch.Valid(g)) { MessageBox.Show(this, Folder + " 폴더가 아닙니다.", Text); return; }
        if (Patch.Running()) { MessageBox.Show(this, "게임을 종료한 뒤 다시 시도하세요.", Text); return; }
        install.Enabled = restore.Enabled = browse.Enabled = false; state.ForeColor = SystemColors.ControlText;
        Action<string, int> log = (m, v) => BeginInvoke((Action)(() => { state.Text = m; bar.Value = v; }));
        try { await Task.Run(() => job(new Patch(g, log))); }
        catch (UnauthorizedAccessException) { error = "파일에 쓸 권한이 없습니다. 이 프로그램을 우클릭하고 '관리자 권한으로 실행'을 누르세요."; }
        catch (Exception x) { error = x.Message; }
        install.Enabled = restore.Enabled = browse.Enabled = true; if (error != null) state.Text = "완료하지 못했습니다.";
        MessageBox.Show(this, error ?? done, Text, MessageBoxButtons.OK, error == null ? MessageBoxIcon.Information : MessageBoxIcon.Error);
    }
    [STAThread]
    static int Main(string[] v)
    {
        if (v.Length == 2 && (v[0] == "/install" || v[0] == "/restore"))
        {
            try { if (!Patch.Valid(v[1])) return 2; if (Patch.Running()) return 3; var p = new Patch(v[1], (m, x) => { }); if (v[0] == "/install") p.Install(); else p.Restore(); return 0; }
            catch (Exception x) { File.WriteAllText(Path.Combine(Path.GetTempPath(), "wiz8ko_error.txt"), x.ToString()); return 1; }
        }
        Application.EnableVisualStyles(); Application.Run(new Win()); return 0;
    }
}
