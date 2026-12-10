# hosts-look

网页打不开、或者打开的不是你以为的那台机器，有时是 hosts 里同一个域名写了两次。

```powershell
python hosts_look.py
python hosts_look.py D:\备份\hosts
```

不带参数就看 `C:\Windows\System32\drivers\etc\hosts`。同一个域名指向不同地址，和重复但地址相同，会分开说。

注释不算。不修改文件。

## 许可

MIT
