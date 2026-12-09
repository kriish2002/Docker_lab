package main
import ("fmt"; "net/http"; "os"; "time"; "log")
func main() {
 if len(os.Args)>1 && os.Args[1]=="healthcheck" { c:=http.Client{Timeout:2*time.Second}; r,e:=c.Get("http://127.0.0.1:8080/"); if e!=nil {os.Exit(1)}; defer r.Body.Close(); if r.StatusCode!=200 {os.Exit(1)}; return }
 http.HandleFunc("/",func(w http.ResponseWriter,r *http.Request){fmt.Fprintln(w,"Hello from a non-root container")}); log.Fatal(http.ListenAndServe(":8080",nil))
}
