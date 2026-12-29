mhs@srv-akademik-250660121045:~/proyek-siakad$ cat uji_beban.sh
#!/bin/bash
URL="http://127.0.0.1/api/"
TOTAL=200
CONC=20

echo "=== UJI BEBAN: $TOTAL request ($CONC paralel) ==="
echo "Host: $(hostname) | Waktu: $(date)"
echo "Swappiness: $(cat /proc/sys/vm/swappiness)"

START=$(date +%s.%N)
seq 1 $TOTAL | xargs -P $CONC -I {} curl -s -o /dev/null -w "%{http_code}\n" "$URL" | sort | uniq -c
END=$(date +%s.%N)

ELAPSED=$(awk "BEGIN {print $END - $START}")
RPS=$(awk "BEGIN {printf \"%.2f\", $TOTAL / $ELAPSED}")

echo "Durasi Total : ${ELAPSED} detik"
echo "Throughput   : ${RPS} req/detik"
echo "--- Status Memori (free -h) ---"
free -h | grep -E "total|Mem|Swap"
echo "--- Docker Stats ---"
docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.MemPerc}}"
