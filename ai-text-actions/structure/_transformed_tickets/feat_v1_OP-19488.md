Admins need a way to understand why background jobs are failing or behaving oddly so they can actually fix the issue.

Here's what happened today: we ran into a problem with a customer on a packaged installation of OpenProject 17.5.0 where jobs were failing with a `NameError` because the worker couldn't load the job. After digging into it, we found out another worker process running OpenProject 17.2.x on a separate host was connected to the same database. Both the 17.5 and 17.2 workers were processing jobs—the 17.5 one worked fine, while the 17.2 one was marking lots of jobs as failed/discarded because it couldn't load things like `ProjectIdentifiers::ConvertProjectToSemanticIdsJob`.

We spotted this via the "Processes" tab in the `good_job` admin interface, which showed the two worker processes running on different machines:

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/921873/content">

Having this "Processes" info available somewhere inside OpenProject itself would really help with diagnosis.

What we'd want out of this:
- Something in OpenProject that reports the number of worker processes and whether they're all running the latest version. Could live in `/health_checks/xxx` endpoints, the Administration > Information page, etc.
- Enough info to diagnose and either upgrade or terminate deviant worker processes:
  - whether all workers are up-to-date (if possible to get this)
  - which version is running (if possible)
  - where the worker is located

Tech notes / ideas on how to get this:
- Active processes can be fetched using `GoodJob::Process.active`
- `GoodJob::Process` instances have a `state` with useful details: `process.state.slice("hostname", "pid", "proctitle").inspect`
- We can probably extend the state with custom info like the OpenProject version:

```text
# config/initializers/good_job_process_version.rb
ActiveSupport.on_load(:good_job_process) do
  # self is GoodJob::Process here
  singleton_class.prepend(Module.new do
    def process_state
      super.merge(openproject_version: OpenProject::VERSION::STRING)
    end
  end)
end
```

Still need to sort out permissions/visibility (who should see it and when it shouldn't be visible), translations for key terms/phrases in key languages, what's out of scope, and make sure the right teams are informed/consulted about the changes.