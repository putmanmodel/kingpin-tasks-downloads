#!/bin/sh
# Obtain these exact verifier bytes through the independently recognized publisher.
set -eu
umask 077
PATH=/usr/bin:/bin:/usr/sbin
export PATH
unset TAR_OPTIONS COPYFILE_DISABLE COPY_EXTENDED_ATTRIBUTES_DISABLE

fail() { printf '%s\n' "$*" >&2; exit 1; }
[ "$#" -ge 4 ] || fail 'Usage: verify-install.sh verify|setup DOWNLOADS PUBLIC_KEY FINGERPRINT [setup options]'
action=$1
downloads=$2
publisher_key=$3
fingerprint=$4
shift 4
case $action in
  verify) [ "$#" -eq 0 ] || fail 'verify accepts no setup options.' ;;
  setup) ;;
  *) fail 'Choose verify or setup.' ;;
esac
case $downloads in /*) ;; *) fail 'Use an absolute download directory.' ;; esac
[ "$(/usr/bin/uname -s)-$(/usr/bin/uname -m)" = Darwin-arm64 ] || fail 'Apple Silicon macOS is required.'
[ "$(/usr/sbin/spctl --status 2>&1)" = 'assessments enabled' ] || fail 'Gatekeeper assessments must be enabled.'

bundle=kingpin-tasks-r7-rc1-darwin-arm64
archive=$bundle.tar.gz
expected_digest=a4177ee5c3f35c91b7e9605b1acd8650b60fdadf566d44e8c9d78635b918bdbf
namespace=kingpin-tasks-release
principal=kingpin-tasks-publisher
work=$(/usr/bin/mktemp -d /private/tmp/kingpin-r4.XXXXXX)
trap '/bin/rm -rf -- "$work"' EXIT
trap 'exit 1' HUP INT TERM

[ -f "$publisher_key" ] && [ ! -L "$publisher_key" ] || fail 'Use the independently supplied public key file.'
read -r key_type key_blob comment < "$publisher_key" || fail 'Could not read the publisher public key.'
[ "$key_type" = ssh-ed25519 ] && [ -n "$key_blob" ] || fail 'Expected an Ed25519 publisher key.'
printf '%s %s\n' "$key_type" "$key_blob" > "$work/publisher.pub"
key_info=$(/usr/bin/ssh-keygen -lf "$work/publisher.pub" -E sha256)
read -r bits actual_fingerprint description <<END
$key_info
END
[ "$actual_fingerprint" = "$fingerprint" ] || fail 'Publisher fingerprint mismatch.'
printf '%s namespaces="%s" %s %s\n' "$principal" "$namespace" "$key_type" "$key_blob" > "$work/allowed_signers"

for file in "$archive" "$archive.sha256" "$archive.sha256.sig"; do
  [ -f "$downloads/$file" ] && [ ! -L "$downloads/$file" ] || fail "Missing regular release file: $file"
  /bin/cp -p "$downloads/$file" "$work/$file"
done
cd "$work"
/usr/bin/ssh-keygen -Y verify -f allowed_signers -I "$principal" -n "$namespace" \
  -s "$archive.sha256.sig" < "$archive.sha256" >&2 || fail 'Publisher signature verification failed.'
printf 'Publisher fingerprint: %s\n' "$actual_fingerprint" >&2
computed=$(/usr/bin/shasum -a 256 "$archive")
printf '%s\n' "$computed" | /usr/bin/cmp -s - "$archive.sha256" || fail 'Signed archive checksum mismatch.'
[ "$computed" = "$expected_digest  $archive" ] || fail 'Archive differs from the independently published release.'
printf 'Authenticated archive: %s\n' "$computed" >&2

# Require the browser's quarantine on the archive and both extracted entry points.
printf 'Archive quarantine: ' >&2
/usr/bin/xattr -p com.apple.quarantine "$archive" >&2 || fail 'Download a quarantined archive in your browser.'
/usr/bin/tar -xzf "$archive"
for entry in "$bundle/install" "$bundle/node/bin/node"; do
  printf 'Quarantine on %s: ' "$entry" >&2
  /usr/bin/xattr -p com.apple.quarantine "$entry" >&2 || fail 'Archive extraction did not preserve quarantine.'
done
/usr/bin/codesign --verify --strict --verbose=2 -R \
  '=anchor apple generic and certificate leaf[field.1.2.840.113635.100.6.1.13] exists and certificate leaf[subject.OU] = "HX7739G8FX"' \
  "$bundle/node/bin/node" >&2
if [ "$action" = setup ]; then
  "./$bundle/install" setup "$@"
fi
