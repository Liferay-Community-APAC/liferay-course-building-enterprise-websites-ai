#!/usr/bin/env bash

#
# Runs at every start of the codespace: writes the activation key from the learner's
# LIFERAY_ACTIVATION_KEY Codespaces secret, unless a key file is already there.
#

set -o errexit
set -o nounset
set -o pipefail

deploy_dir=configs/local/deploy

mkdir -p "${deploy_dir}"

if compgen -G "${deploy_dir}/*.xml" > /dev/null
then
	echo "Activation key: found in ${deploy_dir}."
elif [[ -n "${LIFERAY_ACTIVATION_KEY:-}" ]]
then
	printf '%s\n' "${LIFERAY_ACTIVATION_KEY}" > "${deploy_dir}/activation-key.xml"

	echo "Activation key: written to ${deploy_dir}/activation-key.xml from your Codespaces secret."
else
	echo "Activation key: none yet. Drag your key file onto ${deploy_dir} in the Explorer."
fi
