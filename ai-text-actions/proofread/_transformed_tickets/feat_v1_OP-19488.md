'**As** an admin  
**I want to** understand why some background jobs are failing or behaving odly  
**so that** I can fix it

\----

We encontered an issue today with a customer having a packaged instalation running OpenProject 17.5.0, and the jobs were failing with a `NameError` showing that the worker couldnt load the job.

After investigating we found out that another worker proccess running OpenProject 17.2.x was running on another host and was connected to the same database.&nbsp;

Both the 17.5 and the 17.2 workers were processing jobs. The one running 17.5 was running correctly the one running 17.2 was marking a lot of job as failed discarded becuase it could not load jobs like `ProjectIdentifiers::ConvertProjectToSemanticIdsJob`.

We detected it through the &quot;Processes&quot; tab of the good\_job admin interface. We saw the two worker processes runing on different machines.

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/921873/content">

That would be helpfull to have this &quot;Processes&quot; information somewhere in OpenProject to help diagnosis.

**Acceptance criteria**

*   There is something in OpenProject that can report the number of workers processes and if they are all running the lattest version
    
    *   It could be in /health\_checks/xxx endpoints
        
    *   It could be in Administration &gt; Information page
        
    *   etc.
        
*   The acceptance criteria is to have something able to give information needed to diagnoze and upgrade or terminate deviant worker processes:
    
    *   are all workers up to date (if posible to get this information)
        
    *   wich version is running (if possible)
        
    *   where is the worker located
        

**Technical notes**

*   Active processes can be fetched with `GoodJob::Process.active`
    
*   `GoodJob::Process` instances have a `state` with usefull information: `process.state.slice("hostname", "pid", "proctitle").inspect`
    
*   We can probaly extend state with custom information:
    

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

**Permissions and visibility considerations**

*   _To whom is this feature visible?_
    
*   _When is it not visible?_
    

**Translation considerations**

*   _Key terms and phrases in the key languages_
    

**Out of scope**

*   <br>
    

_Set the_ **To be informed/consulted teams** _field to include all teams necessary to be informed of the changes._'