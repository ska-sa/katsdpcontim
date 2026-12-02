#!groovy

@Library('katsdpjenkins@install_pinned_ng') _
katsdp.killOldJobs()

katsdp.setDependencies([
    'ska-sa/katsdpdockerbase/install_pinned_ng',
    'ska-sa/katpoint/master',
    'ska-sa/katdal/master',
    'ska-sa/katsdpimageutils/master',
    'ska-sa/katsdpservices/master',
    'ska-sa/katsdptelstate/master'])
katsdp.standardBuild(cuda: true,
                     label: 'cpu-avx2',
                     docker_timeout: [time: 90, unit: 'MINUTES'],
                     katsdpdockerbase_ref: 'refs/heads/install_pinned_ng')
katsdp.mail('sdpdev+katsdpcontim@ska.ac.za')
