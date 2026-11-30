#!/bin/bash
S=$(cd "$(dirname "$0")/.." && pwd)
URL=$(jq -r .url $S/upl.json); AK=$(jq -r .auth_key $S/upl.json); RK=$(jq -r .rest_auth_key $S/upl.json)
R=$1
for f in knk-setup.php uninstall.php config.json; do
  FILE=$S/plugin/knk-setup/$f; DEST=wp-content/plugins/knk-setup-$R/$f; SIZE=$(wc -c < $FILE | tr -d ' ')
  a=$(curl -s -o /dev/null -w "%{http_code}" -X POST "$URL/$DEST?override=true" -H "X-Auth: $AK" -H "X-Auth-Rest: $RK" -H "Tus-Resumable: 1.0.0" -H "Upload-Length: $SIZE" -H "Upload-Offset: 0")
  b=$(curl -s -o /dev/null -w "%{http_code}" -X PATCH "$URL/$DEST?override=true" -H "X-Auth: $AK" -H "X-Auth-Rest: $RK" -H "Tus-Resumable: 1.0.0" -H "Content-Type: application/offset+octet-stream" -H "Upload-Offset: 0" --data-binary "@$FILE")
  echo "$f $a $b"
done
